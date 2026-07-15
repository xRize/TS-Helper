function report = TS_Helper_SuperCommand(varargin)
%TS_HELPER_SUPERCOMMAND Execută întregul flux de analiză TS-Helper în MATLAB.
%
% Utilizare
%   TS_Helper_SuperCommand('tf', [2 1], [1 5 6], 'Name', 'H')
%   TS_Helper_SuperCommand('zpk', [-2], [0 -1 -3], 5)
%   TS_Helper_SuperCommand('ss', A, B, C, D, 'Name', 'StateModel')
%   TS_Helper_SuperCommand(tf([2 1], [1 5 6]))
%   TS_Helper_SuperCommand([2 1], [1 5 6])
%   TS_Helper_SuperCommand(zpk([sqrt(2)], [1i -1i], 2))
%   TS_Helper_SuperCommand({[sqrt(2)], [1i -1i], 2})
%   TS_Helper_SuperCommand(sym('(s+sqrt(2))/(s^2+2*s+2)'))
%   TS_Helper_SuperCommand('(s+sqrt(2))/(s^2+2*s+2)')
%
% Funcția acceptă o funcție de transfer SISO, date poli-zerouri-câștig sau un
% model în spațiul de stare. Afișează în fereastra de comenzi un raport cu
% pașii de calcul, returnează aceleași informații în REPORT și creează implicit
% grafice Bode, Nyquist, ale locului rădăcinilor, poli-zerouri și răspunsuri în timp.
%
% Opțiuni nume-valoare
%   'Name'          Numele raportului/modelului (implicit: 'H')
%   'Plot'          true/false; dezactivează figurile pentru execuții în lot
%   'Visible'       'on'/'off'; vizibilitatea figurilor (implicit: 'on')
%   'CheckToolbox'  true/false; verifică mai întâi supercommand_install (implicit: true)
%   'Steps'         true/false; afișează pașii algebrici de derivare (implicit: true)
%   'FractionTolerance' toleranța pentru aproximarea rațională (implicit: 1e-10)
%   'MaxFractionDenominator' numitorul maxim afișat pentru fracții (implicit: 1000)
%
% Cele douăsprezece secțiuni ale raportului sunt:
%   1. Poli și zerouri        2. Stabilitate Routh-Hurwitz
%   3. Răspuns treaptă/impuls/rampă  4. Eroare staționară
%   5. Performanțe în domeniul timpului
%   6. Răspuns în frecvență    7. Locul rădăcinilor
%   8. Proprietăți în spațiul de stare
%   9. Conversie FT-spațiu de stare
%   10. Regimuri de funcționare  11. Moduri în funcție de K
%   12. Sensibilitate și sensibilitate complementară
%
% Utilitar pentru dependențe
%   status = supercommand_install()
%   status = supercommand_install('AutoInstall', true, ...
%                                 'AddonFiles', {'my_addon.mltbx'})
% Toolbox-urile MATLAB furnizate de MathWorks nu pot fi, în general, instalate
% prin matlab.addons.install; utilitarul indică acțiunea necesară în Add-On
% Explorer sau în programul de instalare MathWorks. Poate instala fișiere .mltbx
% furnizate local când este activat indicatorul opțional AutoInstall.

    [args, options] = localExtractOptions(varargin);
    if options.checkToolbox
        dependencyStatus = supercommand_install('Quiet', true);
    else
        dependencyStatus = struct('controlSystem', true, ...
            'signalProcessing', true, 'symbolicMath', true, 'allRequired', true);
    end

    [inputSys, modelName] = localBuildSystem(args);
    if ~isempty(options.name)
        modelName = options.name;
    end
    localValidateSISO(inputSys);
    sys = localMinrealIfPossible(inputSys);

    if options.plot
        oldVisible = get(0, 'DefaultFigureVisible');
        set(0, 'DefaultFigureVisible', options.visible);
        cleanupVisible = onCleanup(@() set(0, 'DefaultFigureVisible', oldVisible)); %#ok<NASGU>
    end

    report = struct();
    report.name = modelName;
    report.inputSystem = inputSys;
    report.system = sys;
    report.dependencies = dependencyStatus;
    report.analyses = struct();
    report.errors = {};

    fprintf('\n============================================================\n');
    fprintf(' TS-HELPER MATLAB SUPER-COMMAND: %s\n', modelName);
    fprintf('============================================================\n');
    report.normalization = localAnalyzeNormalization(inputSys, sys, modelName, options);
    fprintf('Modelul: %s\n', localSystemDescription(sys));

    [report.analyses.polesZeros, err] = localAttempt( ...
        @() localAnalyzePolesZeros(sys, modelName, options), ...
        'Poli și zerouri');
    report.errors = localAppendError(report.errors, err);

    [report.analyses.stability, err] = localAttempt( ...
        @() localAnalyzeStability(sys, modelName, options), 'Stabilitate Routh-Hurwitz');
    report.errors = localAppendError(report.errors, err);

    [report.analyses.timeResponse, err] = localAttempt( ...
        @() localAnalyzeTimeResponse(sys, modelName, options), ...
        'Răspuns în timp');
    report.errors = localAppendError(report.errors, err);

    [report.analyses.steadyStateError, err] = localAttempt( ...
        @() localAnalyzeSteadyStateError(sys, modelName, options), ...
        'Eroare staționară');
    report.errors = localAppendError(report.errors, err);

    [report.analyses.performance, err] = localAttempt( ...
        @() localAnalyzePerformance(sys, modelName, options), ...
        'Performanțe în domeniul timpului');
    report.errors = localAppendError(report.errors, err);

    [report.analyses.frequency, err] = localAttempt( ...
        @() localAnalyzeFrequency(sys, modelName, options), ...
        'Răspuns în frecvență');
    report.errors = localAppendError(report.errors, err);

    [report.analyses.rootLocus, err] = localAttempt( ...
        @() localAnalyzeRootLocus(sys, modelName, options), 'Locul rădăcinilor');
    report.errors = localAppendError(report.errors, err);

    [report.analyses.stateSpace, err] = localAttempt( ...
        @() localAnalyzeStateSpace(sys, modelName, options), 'Proprietăți în spațiul de stare');
    report.errors = localAppendError(report.errors, err);

    [report.analyses.tfToStateSpace, err] = localAttempt( ...
        @() localAnalyzeTfToStateSpace(sys, modelName, options), ...
        'Conversie FT-spațiu de stare');
    report.errors = localAppendError(report.errors, err);

    [report.analyses.operatingRegimes, err] = localAttempt( ...
        @() localAnalyzeOperatingRegimes(sys, modelName, options), ...
        'Regimuri de funcționare');
    report.errors = localAppendError(report.errors, err);

    [report.analyses.modesByGain, err] = localAttempt( ...
        @() localAnalyzeModesByGain(sys, modelName, options), ...
        'Moduri în funcție de K');
    report.errors = localAppendError(report.errors, err);

    [report.analyses.sensitivity, err] = localAttempt( ...
        @() localAnalyzeSensitivity(sys, modelName, options), ...
        'Sensibilitate');
    report.errors = localAppendError(report.errors, err);

    if isempty(report.errors)
        report.status = 'complete';
        fprintf('\nToate cele douăsprezece analize au fost finalizate cu succes.\n');
    else
        report.status = 'partial';
        fprintf('\nFinalizat cu %d secțiune(i) indisponibilă(e).\n', numel(report.errors));
    end
    fprintf('============================================================\n\n');
end


function status = supercommand_install(varargin)
%SUPERCOMMAND_INSTALL Verifică dependențele MATLAB ale super-comenzii.
%   STATUS = SUPERCOMMAND_INSTALL() verifică Control System Toolbox și
%   raportează disponibilitatea opțională a Signal Processing Toolbox și
%   Symbolic Math Toolbox. Folosiți 'AutoInstall', true doar cu fișiere .mltbx
%   locale; toolbox-urile MathWorks licențiate trebuie instalate prin Add-On
%   Explorer sau programul de instalare MATLAB.

    p = inputParser;
    addParameter(p, 'AutoInstall', false, @(x) islogical(x) || isnumeric(x));
    addParameter(p, 'AddonFiles', {}, @(x) ischar(x) || iscell(x) || isstring(x));
    addParameter(p, 'Quiet', false, @(x) islogical(x) || isnumeric(x));
    parse(p, varargin{:});
    quiet = logical(p.Results.Quiet);

    status = struct();
    status.controlSystem = localToolboxAvailable('Control System Toolbox', ...
        'Control_Toolbox');
    status.signalProcessing = localToolboxAvailable('Signal Processing Toolbox', ...
        'Signal_Toolbox');
    status.symbolicMath = localToolboxAvailable('Symbolic Math Toolbox', ...
        'Symbolic_Toolbox');
    status.allRequired = status.controlSystem;

    if ~quiet
        fprintf('\nVerificarea dependențelor MATLAB pentru TS-Helper\n');
        localPrintDependency('Control System Toolbox', status.controlSystem, true);
        localPrintDependency('Signal Processing Toolbox', status.signalProcessing, false);
        localPrintDependency('Symbolic Math Toolbox', status.symbolicMath, false);
        if ~status.controlSystem
            fprintf(['Lipsește o dependență obligatorie. Instalați Control System Toolbox ', ...
                'din Home > Add-Ons > Get Add-Ons, apoi reporniți MATLAB.\n']);
        end
        fprintf(['Signal Processing și Symbolic Math sunt opționale pentru acest fișier; ', ...
            'implementarea numerică folosește MATLAB de bază și Control System Toolbox.\n']);
    end

    files = p.Results.AddonFiles;
    if ischar(files) || isstring(files)
        files = cellstr(files);
    end
    if logical(p.Results.AutoInstall) && ~isempty(files)
        for i = 1:numel(files)
            addonFile = char(files{i});
            if exist(addonFile, 'file') ~= 2 || ~endsWith(lower(addonFile), '.mltbx')
                warning('TS_Helper_SuperCommand:InvalidAddon', ...
                    'Se omite fișierul inexistent sau care nu are extensia .mltbx: %s', addonFile);
                continue;
            end
            if exist('matlab.addons.install', 'file') == 2
                matlab.addons.install(addonFile);
            else
                warning('TS_Helper_SuperCommand:AddOnInstallUnavailable', ...
                    'matlab.addons.install nu este disponibil pentru %s.', addonFile);
            end
        end
    end
end


function tfAvailable = localToolboxAvailable(productName, licenseFeature)
    tfAvailable = false;
    try
        installed = ver;
        names = {installed.Name};
        tfAvailable = any(strcmpi(names, productName));
    catch
        % Continuă cu verificarea licenței de mai jos.
    end
    try
        tfAvailable = tfAvailable || logical(license('test', licenseFeature));
    catch
        % Unele medii compatibile cu MATLAB nu implementează license().
    end
end


function localPrintDependency(name, available, required)
    if available
        state = 'disponibil';
    else
        state = 'lipsă';
    end
    if required
        suffix = ' (obligatoriu)';
    else
        suffix = ' (opțional)';
    end
    fprintf('  %-32s %s%s\n', name, state, suffix);
end


function [args, options] = localExtractOptions(inputArgs)
    options = struct('name', '', 'plot', true, 'visible', 'on', ...
        'checkToolbox', true, 'steps', true, 'fractionTolerance', 1e-10, ...
        'maxFractionDenominator', 1000);
    args = {};
    i = 1;
    while i <= numel(inputArgs)
        value = inputArgs{i};
        if (ischar(value) || isstring(value)) && i < numel(inputArgs)
            key = lower(char(value));
            nextValue = inputArgs{i + 1};
            switch key
                case 'name'
                    options.name = char(nextValue);
                    i = i + 2;
                    continue;
                case 'plot'
                    options.plot = logical(nextValue);
                    i = i + 2;
                    continue;
                case 'visible'
                    options.visible = char(nextValue);
                    if ~ismember(lower(options.visible), {'on', 'off'})
                        error('TS_Helper_SuperCommand:InvalidVisible', ...
                            '''Visible'' trebuie să fie ''on'' sau ''off''.');
                    end
                    i = i + 2;
                    continue;
                case 'checktoolbox'
                    options.checkToolbox = logical(nextValue);
                    i = i + 2;
                    continue;
                case 'steps'
                    options.steps = logical(nextValue);
                    i = i + 2;
                    continue;
                case 'fractiontolerance'
                    if ~isnumeric(nextValue) || ~isscalar(nextValue) || ...
                            ~isfinite(nextValue) || nextValue <= 0
                        error('TS_Helper_SuperCommand:InvalidFractionTolerance', ...
                            '''FractionTolerance'' trebuie să fie un scalar pozitiv finit.');
                    end
                    options.fractionTolerance = double(nextValue);
                    i = i + 2;
                    continue;
                case 'maxfractiondenominator'
                    if ~isnumeric(nextValue) || ~isscalar(nextValue) || ...
                            ~isfinite(nextValue) || nextValue < 1 || nextValue ~= floor(nextValue)
                        error('TS_Helper_SuperCommand:InvalidFractionDenominator', ...
                            '''MaxFractionDenominator'' trebuie să fie un întreg pozitiv.');
                    end
                    options.maxFractionDenominator = double(nextValue);
                    i = i + 2;
                    continue;
            end
        end
        args{end + 1} = value; %#ok<AGROW>
        i = i + 1;
    end
end


function [sys, modelName] = localBuildSystem(args)
    if isempty(args)
        error('TS_Helper_SuperCommand:MissingInput', ...
            'Furnizați o definiție de sistem tf, zpk, ss sau bazată pe coeficienți.');
    end

    explicitName = localNameFromArgs(args);
    if numel(args) == 1 && (isa(args{1}, 'tf') || isa(args{1}, 'ss') || isa(args{1}, 'zpk'))
        sys = args{1};
    elseif numel(args) == 1 && (iscell(args{1}) || isstruct(args{1}))
        sys = localBuildZpkArray(args{1});
    elseif numel(args) == 1 && isa(args{1}, 'sym')
        sys = localBuildSymbolicTransferFunction(args{1});
    elseif (ischar(args{1}) || isstring(args{1}))
        kind = lower(char(args{1}));
        switch kind
            case 'tf'
                if numel(args) < 3
                    error('TS_Helper_SuperCommand:InvalidTF', ...
                        'Folosiți TS_Helper_SuperCommand(''tf'', numărător, numitor).');
                end
                sys = tf(args{2}, args{3});
            case 'zpk'
                if numel(args) == 2 && (iscell(args{2}) || isstruct(args{2}))
                    sys = localBuildZpkArray(args{2});
                elseif numel(args) < 4
                    error('TS_Helper_SuperCommand:InvalidZPK', ...
                        'Folosiți zpk(z,p,k), o celulă {z,p,k} sau o structură cu câmpurile z/p/k.');
                else
                    sys = zpk(args{2}, args{3}, args{4});
                end
            case 'ss'
                if numel(args) < 5
                    error('TS_Helper_SuperCommand:InvalidSS', ...
                        'Folosiți TS_Helper_SuperCommand(''ss'', A, B, C, D).');
                end
                sys = ss(args{2}, args{3}, args{4}, args{5});
            otherwise
                sys = localBuildSymbolicTransferFunction(args{1});
        end
    elseif numel(args) >= 2 && isnumeric(args{1}) && isnumeric(args{2})
        sys = tf(args{1}, args{2});
    else
        error('TS_Helper_SuperCommand:InvalidInput', ...
            'Intrarea trebuie să fie un obiect nativ tf/ss/zpk sau un constructor acceptat.');
    end

    if isempty(explicitName)
        modelName = 'H';
    else
        modelName = explicitName;
    end
end


function sys = localBuildZpkArray(value)
    if iscell(value)
        if numel(value) ~= 3
            error('TS_Helper_SuperCommand:InvalidZPKArray', ...
                'O celulă ZPK trebuie să conțină exact {zerouri, poli, câștig}.');
        end
        z = value{1}; p = value{2}; k = value{3};
    elseif isstruct(value)
        if ~isscalar(value)
            error('TS_Helper_SuperCommand:InvalidZPKArray', ...
                'Structura ZPK trebuie să fie scalară; transmiteți câte un sistem pentru fiecare raport.');
        end
        fields = fieldnames(value);
        zField = localFindField(fields, {'z', 'zeros'});
        pField = localFindField(fields, {'p', 'poles'});
        kField = localFindField(fields, {'k', 'gain'});
        if isempty(zField) || isempty(pField) || isempty(kField)
            error('TS_Helper_SuperCommand:InvalidZPKArray', ...
                'Structura ZPK trebuie să aibă câmpurile z/zeros, p/poles și k/gain.');
        end
        z = value.(zField); p = value.(pField); k = value.(kField);
    else
        error('TS_Helper_SuperCommand:InvalidZPKArray', ...
            'Datele ZPK trebuie să fie o celulă {zerouri,poli,câștig} sau o structură echivalentă.');
    end
    if ~isnumeric(z) || ~isnumeric(p) || ~isnumeric(k) || ~isscalar(k)
        error('TS_Helper_SuperCommand:InvalidZPKArray', ...
            'Zerourile, polii și câștigul ZPK trebuie să fie numerice, iar câștigul scalar.');
    end
    sys = zpk(z, p, k);
end


function fieldName = localFindField(fields, candidates)
    fieldName = '';
    for i = 1:numel(candidates)
        match = find(strcmpi(fields, candidates{i}), 1, 'first');
        if ~isempty(match)
            fieldName = fields{match};
            return;
        end
    end
end


function sys = localBuildSymbolicTransferFunction(expression)
    try
        if ischar(expression) || isstring(expression)
            expressionText = regexprep(char(expression), ...
                '(?<![A-Za-z0-9_])([ij])(?![A-Za-z0-9_])', '1i');
            expression = str2sym(expressionText);
        end
        if ~isa(expression, 'sym')
            error('Expresia trebuie să fie simbolică sau un șir de caractere în variabila s.');
        end
        variables = symvar(expression);
        for i = 1:numel(variables)
            variableName = char(variables(i));
            if strcmpi(variableName, 'i') || strcmpi(variableName, 'j')
                expression = subs(expression, variables(i), sym(1i));
            end
        end
        variables = symvar(expression);
        if isempty(variables)
            sys = tf(double(expression), 1);
            return;
        end
        if numel(variables) ~= 1
            error('H(s) trebuie să conțină exact o variabilă simbolică; au fost găsite %d.', numel(variables));
        end
        [numerator, denominator] = numden(together(expression));
        numCoefficients = double(sym2poly(numerator));
        denCoefficients = double(sym2poly(denominator));
        if any(~isfinite(numCoefficients)) || any(~isfinite(denCoefficients))
            error('H(s) conține coeficienți nenumerici sau care nu sunt fini.');
        end
        sys = tf(numCoefficients, denCoefficients);
    catch ME
        error('TS_Helper_SuperCommand:InvalidExpression', ...
            'Expresia H(s) nu a putut fi convertită: %s', ME.message);
    end
end


function name = localNameFromArgs(args)
    name = '';
    for i = 1:(numel(args) - 1)
        if (ischar(args{i}) || isstring(args{i})) && strcmpi(char(args{i}), 'name')
            name = char(args{i + 1});
            return;
        end
    end
end


function localValidateSISO(sys)
    if size(sys, 1) ~= 1 || size(sys, 2) ~= 1
        error('TS_Helper_SuperCommand:MIMOUnsupported', ...
            'TS-Helper SuperCommand acceptă momentan doar sisteme SISO.');
    end
end


function sys = localMinrealIfPossible(sys)
    try
        sys = minreal(sys, [], false);
    catch
        try
            sys = minreal(sys);
        catch
            % Păstrează modelul inițial dacă mediul compatibil nu oferă minreal.
        end
    end
end


function description = localSystemDescription(sys)
    try
        [num, den] = tfdata(tf(sys), 'v');
        description = sprintf('H(s) = (%s) / (%s)', ...
            localPolyString(num), localPolyString(den));
    catch
        description = class(sys);
    end
end


function [value, err] = localAttempt(fn, label)
    try
        value = fn();
        err = '';
    catch ME
        value = struct('status', 'unavailable', 'label', label, ...
            'message', ME.message);
        err = sprintf('%s: %s', label, ME.message);
        fprintf('\n[AVERTISMENT] %s\n', err);
    end
end


function errors = localAppendError(errors, err)
    if ~isempty(err)
        errors{end + 1} = err; %#ok<AGROW>
    end
end


function [cancelled, remainingPoles, remainingZeros] = localMatchCancellations(poles, zeroValues)
    poles = poles(:);
    zeroValues = zeroValues(:);
    used = false(size(zeroValues));
    cancelled = zeros(0, 2);
    for i = 1:numel(poles)
        available = find(~used);
        if isempty(available)
            break;
        end
        [distance, position] = min(abs(zeroValues(available) - poles(i)));
        if distance < 1e-7 * max(1, abs(poles(i)))
            j = available(position);
            cancelled(end + 1, :) = [poles(i), zeroValues(j)]; %#ok<AGROW>
            used(j) = true;
        end
    end
    matchedPoles = false(size(poles));
    for i = 1:size(cancelled, 1)
        candidates = find(~matchedPoles);
        [~, position] = min(abs(poles(candidates) - cancelled(i, 1)));
        matchedPoles(candidates(position)) = true;
    end
    remainingPoles = poles(~matchedPoles);
    remainingZeros = zeroValues(~used);
end


function localPrintPolynomialSolve(coeffs, rootType)
    coeffs = localTrimLeadingZeros(coeffs);
    degree = numel(coeffs) - 1;
    if degree <= 0
        fprintf('  Polinom constant: nu există rădăcini finite de tip %s.\n', rootType);
    elseif degree == 1
        root = -coeffs(2) / coeffs(1);
        fprintf('  Formula liniară: %s = -a0/a1 = -(%s)/(%s) = %s.\n', ...
            rootType, localNumberString(coeffs(2)), localNumberString(coeffs(1)), ...
            localNumberString(root));
    elseif degree == 2
        discriminant = coeffs(2)^2 - 4 * coeffs(1) * coeffs(3);
        rootPlus = (-coeffs(2) + sqrt(discriminant)) / (2 * coeffs(1));
        rootMinus = (-coeffs(2) - sqrt(discriminant)) / (2 * coeffs(1));
        fprintf('  Formula de gradul al doilea: discriminantul = b^2 - 4ac = %s.\n', ...
            localNumberString(discriminant));
        fprintf('  %s_1 = (-b + sqrt(discriminant))/(2a) = %s.\n', ...
            rootType, localNumberString(rootPlus));
        fprintf('  %s_2 = (-b - sqrt(discriminant))/(2a) = %s.\n', ...
            rootType, localNumberString(rootMinus));
    else
        rootsFound = roots(coeffs);
        fprintf('  Pentru gradul %d: MATLAB calculează toate rădăcinile matricei companion.\n', degree);
        for i = 1:numel(rootsFound)
            residual = polyval(coeffs, rootsFound(i));
            fprintf('  %s_%d = %s; reziduul prin înlocuire P(rădăcină) = %s.\n', ...
                rootType, i, localNumberString(rootsFound(i)), localNumberString(residual));
        end
    end
end


function text = localFactoredPolynomial(coeffs, variable)
    coeffs = localTrimLeadingZeros(coeffs);
    if numel(coeffs) == 1
        text = localNumberString(coeffs(1));
        return;
    end
    factorParts = cell(1, numel(coeffs) - 1);
    rootsFound = roots(coeffs);
    for i = 1:numel(rootsFound)
        factorParts{i} = sprintf('(%s - (%s))', variable, localNumberString(rootsFound(i)));
    end
    text = sprintf('%s*%s', localNumberString(coeffs(1)), strjoin(factorParts, '*'));
end


function result = localAnalyzeNormalization(inputSys, simplifiedSys, name, options)
%LOCALANALYZENORMALIZATION Afișează valorile complexe/iraționale și simplificările.
    original = tf(inputSys);
    simplified = tf(simplifiedSys);
    [num0, den0] = tfdata(original, 'v');
    [num1, den1] = tfdata(simplified, 'v');
    p0 = pole(original);
    z0 = zero(original);
    p1 = pole(simplified);
    z1 = zero(simplified);
    [cancelled, remainingPoles, remainingZeros] = ...
        localMatchCancellations(p0, z0);
    [fractionNum, numError, numAccepted] = localRationalizeVector( ...
        num0, options.fractionTolerance, options.maxFractionDenominator);
    [fractionDen, denError, denAccepted] = localRationalizeVector( ...
        den0, options.fractionTolerance, options.maxFractionDenominator);
    fractionValidation = localValidateFractionalModel(num0, den0, ...
        fractionNum, fractionDen, options.fractionTolerance);

    result = struct('originalNumerator', num0, 'originalDenominator', den0, ...
        'simplifiedNumerator', num1, 'simplifiedDenominator', den1, ...
        'originalPoles', p0, 'originalZeros', z0, 'simplifiedPoles', p1, ...
        'simplifiedZeros', z1, 'cancelledPairs', cancelled, ...
        'fractionalNumerator', fractionNum, 'fractionalDenominator', fractionDen, ...
        'fractionalNumeratorError', numError, 'fractionalDenominatorError', denError, ...
        'fractionalNumeratorAccepted', numAccepted, ...
        'fractionalDenominatorAccepted', denAccepted, ...
        'fractionValidation', fractionValidation);

    localHeader('0. NORMALIZAREA ȘI SIMPLIFICAREA INTRĂRII', name);
    fprintf('Forma dezvoltată inițială: H(s) = (%s) / (%s)\n', ...
        localPolyString(num0), localPolyString(den0));
    fprintf('Forma rațională redusă: H(s) = (%s) / (%s)\n', ...
        localPolyString(fractionNum, options.fractionTolerance, options.maxFractionDenominator), ...
        localPolyString(fractionDen, options.fractionTolerance, options.maxFractionDenominator));
    fprintf(['Validarea fracțiilor în MATLAB: eroarea maximă a coeficienților = %s, ', ...
        'eroarea maximă H(s) pe punctele de test = %s, echivalentă = %s.\n'], ...
        localNumberString(max([numError(:); denError(:)])), ...
        localNumberString(fractionValidation.maxTransferError), ...
        localYesNo(fractionValidation.equivalentAtSamples));
    if any(~numAccepted) || any(~denAccepted)
        fprintf(['Unele valori nu au fost transformate în fracții simple: ', ...
            's-a păstrat reprezentarea numerică pentru a evita o aproximare falsă.\n']);
    end
    fprintf('Forma factorizată inițială: H(s) = (%s) / (%s)\n', ...
        localFactoredPolynomial(num0, 's'), localFactoredPolynomial(den0, 's'));
    fprintf('Polii inițiali: %s\n', localComplexList(p0));
    fprintf('Zerourile inițiale: %s\n', localComplexList(z0));
    if options.steps
        fprintf('MATLAB evaluează numeric i, perechile complexe și valorile iraționale precum sqrt(2);\n');
        fprintf('valorile sunt păstrate ca numere complexe double și nu sunt rotunjite la numere raționale.\n');
        if isempty(cancelled)
            fprintf('Verificarea simplificării: nicio pereche pol-zero nu s-a potrivit în toleranța 1e-7.\n');
        else
            fprintf('Pașii de simplificare (factori pol-zero):\n');
            for i = 1:size(cancelled, 1)
                fprintf('  (s - (%s))/(s - (%s)) -> 1\n', ...
                    localNumberString(cancelled(i, 2)), localNumberString(cancelled(i, 1)));
            end
        end
    end
    fprintf('Forma dezvoltată simplificată: H(s) = (%s) / (%s)\n', ...
        localPolyString(num1), localPolyString(den1));
    fprintf('Forma factorizată simplificată: H(s) = (%s) / (%s)\n', ...
        localFactoredPolynomial(num1, 's'), localFactoredPolynomial(den1, 's'));
    fprintf('Polii simplificați: %s\n', localComplexList(p1));
    fprintf('Zerourile simplificate: %s\n', localComplexList(z1));
    result.remainingPoles = remainingPoles;
    result.remainingZeros = remainingZeros;
end


function [approximated, errors, accepted] = localRationalizeVector(values, tolerance, maxDenominator)
    values = values(:).';
    approximated = values;
    errors = zeros(size(values));
    accepted = false(size(values));
    for i = 1:numel(values)
        [approximated(i), errors(i), accepted(i)] = localRationalApproximation( ...
            values(i), tolerance, maxDenominator);
    end
end


function [approximated, errorValue, accepted] = localRationalApproximation(value, tolerance, maxDenominator)
    approximated = value;
    errorValue = 0;
    accepted = false;
    if ~isfinite(value)
        return;
    end

    [realPart, realError, realAccepted] = localRealRationalApproximation( ...
        real(value), tolerance, maxDenominator);
    [imagPart, imagError, imagAccepted] = localRealRationalApproximation( ...
        imag(value), tolerance, maxDenominator);
    approximated = realPart + 1i * imagPart;
    errorValue = abs(value - approximated);
    accepted = realAccepted && imagAccepted && errorValue <= ...
        tolerance * max(1, abs(value));
    if ~accepted
        approximated = value;
        errorValue = 0;
    end
    errorValue = max(errorValue, max(realError, imagError));
end


function [approximated, errorValue, accepted] = localRealRationalApproximation(value, tolerance, maxDenominator)
    approximated = value;
    errorValue = 0;
    accepted = false;
    scaleTolerance = tolerance * max(1, abs(value));
    if abs(value) <= scaleTolerance
        approximated = 0;
        errorValue = abs(value);
        accepted = true;
        return;
    end

    [numerator, denominator] = rat(value, scaleTolerance);
    if ~isscalar(numerator) || ~isscalar(denominator) || denominator == 0 || ...
            abs(denominator) > maxDenominator
        return;
    end
    numerator = round(numerator);
    denominator = round(denominator);
    if denominator < 0
        numerator = -numerator;
        denominator = -denominator;
    end
    commonFactor = gcd(abs(numerator), abs(denominator));
    if commonFactor > 1
        numerator = numerator / commonFactor;
        denominator = denominator / commonFactor;
    end
    candidate = numerator / denominator;
    errorValue = abs(value - candidate);
    if errorValue <= scaleTolerance
        approximated = candidate;
        accepted = true;
    else
        errorValue = 0;
    end
end


function validation = localValidateFractionalModel(num, den, fractionalNum, fractionalDen, tolerance)
    num = num(:).';
    den = den(:).';
    fractionalNum = fractionalNum(:).';
    fractionalDen = fractionalDen(:).';
    coefficientError = max([abs(localPadPoly(num, fractionalNum)), ...
        abs(localPadPoly(den, fractionalDen))]);
    samples = [0.37, -0.61, 1.13 + 0.47i, -1.41 + 0.29i];
    maxTransferError = 0;
    checkedSamples = 0;
    equivalentAtSamples = true;
    for i = 1:numel(samples)
        originalDenominator = polyval(den, samples(i));
        fractionalDenominator = polyval(fractionalDen, samples(i));
        if abs(originalDenominator) <= eps || abs(fractionalDenominator) <= eps
            continue;
        end
        originalValue = polyval(num, samples(i)) / originalDenominator;
        fractionalValue = polyval(fractionalNum, samples(i)) / fractionalDenominator;
        transferError = abs(originalValue - fractionalValue);
        maxTransferError = max(maxTransferError, transferError);
        checkedSamples = checkedSamples + 1;
        if transferError > 100 * tolerance * max(1, abs(originalValue))
            equivalentAtSamples = false;
        end
    end
    validation = struct('coefficientMaxError', coefficientError, ...
        'maxTransferError', maxTransferError, 'samplePoints', samples, ...
        'checkedSamples', checkedSamples, ...
        'equivalentAtSamples', equivalentAtSamples && checkedSamples > 0);
end


function result = localAnalyzePolesZeros(sys, name, options)
    G = tf(sys);
    p = pole(G);
    z = zero(G);
    tol = 1e-8;
    result = struct('poles', p, 'zeros', z, 'isStable', all(real(p) < -tol), ...
        'isMarginal', all(real(p) <= tol) && any(abs(real(p)) <= tol));

    localHeader('1. POLI ȘI ZEROURI', name);
    [num, den] = tfdata(G, 'v');
    fprintf('H(s) = (%s) / (%s)\n', localPolyString(num), localPolyString(den));
    fprintf('Poli (%d): %s\n', numel(p), localComplexList(p));
    fprintf('Zerouri (%d): %s\n', numel(z), localComplexList(z));
    if options.steps
        fprintf('Calculul polilor: rezolvați D(s) = %s = 0.\n', localPolyString(den));
        localPrintPolynomialSolve(den, 'pol');
        fprintf('Calculul zerourilor: rezolvați N(s) = %s = 0.\n', localPolyString(num));
        localPrintPolynomialSolve(num, 'zero');
        fprintf('Verificarea factorizării: D(s) = %s; N(s) = %s.\n', ...
            localFactoredPolynomial(den, 's'), localFactoredPolynomial(num, 's'));
    end
    if result.isStable
        fprintf('Clasificare: stabil asimptotic/BIBO (toți polii au Re(s) < 0).\n');
    elseif result.isMarginal
        fprintf('Clasificare: marginal; polii se află pe axa imaginară.\n');
    else
        fprintf('Clasificare: instabil; cel puțin un pol se află în semiplanul drept.\n');
    end

    if options.plot
        try
            figure('Name', [name ' - Harta poli-zerouri']);
            pzmap(G); grid on;
            title(['Harta poli-zerouri: ' name]);
        catch ME
            warning('TS_Helper_SuperCommand:PZPlot', 'Graficul poli-zerouri nu este disponibil: %s', ME.message);
        end
    end
end


function result = localAnalyzeStability(sys, name, options)
    G = tf(sys);
    [~, den] = tfdata(G, 'v');
    den = localTrimLeadingZeros(den);
    [table, specialRows, rousSteps] = localRouthTable(den);
    p = roots(den);
    tol = 1e-7;
    rHP = sum(real(p) > tol);
    axisPoles = sum(abs(real(p)) <= tol);
    result = struct('table', table, 'specialRows', specialRows, ...
        'rightHalfPlanePoles', rHP, 'imaginaryAxisPoles', axisPoles, ...
        'isStable', rHP == 0 && axisPoles == 0);

    localHeader('2. STABILITATE ROUTH-HURWITZ', name);
    fprintf('Tabelul Routh (prima coloană determină schimbările de semn):\n');
    for i = 1:size(table, 1)
        fprintf('  %s\n', localNumberList(table(i, :)));
    end
    if options.steps
        fprintf('Construirea tabelului Routh folosește R(i,j) = (R(i-1,1)*R(i-2,j+1) - ...\n');
        fprintf('  R(i-2,1)*R(i-1,j+1))/R(i-1,1), cu puteri descrescătoare din 2 în 2.\n');
        for i = 1:numel(rousSteps)
            fprintf('  %s\n', rousSteps{i});
        end
    end
    signs = sign(table(:, 1));
    signs = signs(signs ~= 0 & isfinite(signs));
    signChanges = sum(signs(1:end-1) .* signs(2:end) < 0);
    fprintf('Schimbări de semn: %d (numărul Routh de rădăcini în semiplanul drept).\n', signChanges);
    if ~isempty(specialRows)
        fprintf('Caz special: rândurile complet nule au fost înlocuite folosind derivatele polinomului auxiliar.\n');
    end
    fprintf('Verificare numerică: %d pol(i) în semiplanul drept, %d pol(i) pe axa imaginară.\n', rHP, axisPoles);
    if result.isStable
        fprintf('Concluzie: stabil.\n');
    elseif rHP == 0
        fprintf('Concluzie: marginal, dar nu stabil asimptotic/BIBO.\n');
    else
        fprintf('Concluzie: instabil.\n');
    end
end


function [table, specialRows, rousSteps] = localRouthTable(coeffs)
    coeffs = coeffs(:).';
    n = numel(coeffs) - 1;
    if n < 1
        table = coeffs;
        specialRows = [];
        rousSteps = {};
        return;
    end
    cols = ceil((n + 1) / 2);
    table = zeros(n + 1, cols);
    table(1, 1:numel(coeffs(1:2:end))) = coeffs(1:2:end);
    table(2, 1:numel(coeffs(2:2:end))) = coeffs(2:2:end);
    specialRows = [];
    rousSteps = {};
    epsRouth = 1e-9;
    for row = 3:(n + 1)
        above = table(row - 2, :);
        current = table(row - 1, :);
        if all(abs(current) < epsRouth)
            specialRows(end + 1) = row - 1; %#ok<AGROW>
            % Rândul imediat superior rândului nul definește polinomul auxiliar;
            % gradul său scade cu unu pentru fiecare rând Routh.
            degree = n - (row - 3);
            powers = degree:-2:0;
            derivative = current;
            derivative(:) = 0;
            for j = 1:min(numel(powers), cols)
                if powers(j) > 0
                    derivative(j) = powers(j) * above(j);
                end
            end
            current = derivative;
            table(row - 1, :) = current;
            rousSteps{end + 1} = sprintf('Rând complet nul la s^%d: se înlocuiește cu d/ds al polinomului auxiliar -> %s.', ...
                degree - 1, localNumberList(current)); %#ok<AGROW>
        end
        pivot = current(1);
        if abs(pivot) < epsRouth
            pivot = epsRouth;
            table(row - 1, 1) = pivot;
        end
        for col = 1:(cols - 1)
            table(row, col) = (pivot * above(col + 1) - above(1) * current(col + 1)) / pivot;
            rousSteps{end + 1} = sprintf('R(%d,%d) = (%s*%s - %s*%s)/%s = %s.', ...
                row, col, localNumberString(pivot), localNumberString(above(col + 1)), ...
                localNumberString(above(1)), localNumberString(current(col + 1)), ...
                localNumberString(pivot), localNumberString(table(row, col))); %#ok<AGROW>
        end
    end
end


function result = localAnalyzeTimeResponse(sys, name, options)
    G = tf(sys);
    [num, den] = tfdata(G, 'v');
    proper = numel(num) <= numel(den);
    result = struct('isProper', proper);
    localHeader('3. RĂSPUNS LA TREAPTĂ, IMPULS ȘI RAMPĂ', name);
    if ~proper
        fprintf('Funcția de transfer este improprie; graficele pentru treaptă/impuls nu sunt generate.\n');
        result.status = 'skipped_improper';
        return;
    end

    t = localTimeVector(G);
    [yStep, tStep] = step(G, t);
    [yImpulse, tImpulse] = impulse(G, t);
    [yRamp, tRamp] = lsim(G, t, t);
    result.time = t;
    result.step = yStep;
    result.impulse = yImpulse;
    result.ramp = yRamp;
    result.stepInfo = stepinfo(yStep, tStep);

    fprintf('Răspuns la treaptă: y(0+) = %s, y(final) = %s.\n', ...
        localNumberString(yStep(1)), localNumberString(yStep(end)));
    fprintf('Răspuns la impuls: y(0+) = %s.\n', localNumberString(yImpulse(1)));
    fprintf('Răspuns la rampă: y(final) = %s la t = %s s.\n', ...
        localNumberString(yRamp(end)), localNumberString(t(end)));
    if options.steps
        fprintf('Transformatele intrărilor: treaptă U(s)=1/s, impuls U(s)=1, rampă U(s)=1/s^2.\n');
        localPrintResidues(num, den);
    end

    if options.plot
        try
            figure('Name', [name ' - Răspunsuri în timp']);
            subplot(3, 1, 1); plot(tStep, yStep, 'LineWidth', 1.4); grid on;
            title(['Răspuns la treaptă unitară: ' name]); xlabel('Timp (s)'); ylabel('y(t)');
            subplot(3, 1, 2); plot(tImpulse, yImpulse, 'LineWidth', 1.4); grid on;
            title('Răspuns la impuls unitar'); xlabel('Timp (s)'); ylabel('y(t)');
            subplot(3, 1, 3); plot(tRamp, yRamp, 'LineWidth', 1.4); grid on;
            title('Răspuns la rampă unitară'); xlabel('Timp (s)'); ylabel('y(t)');
        catch ME
            warning('TS_Helper_SuperCommand:TimePlot', 'Graficul răspunsului în timp nu este disponibil: %s', ME.message);
        end
    end
end


function t = localTimeVector(G)
    p = pole(G);
    if isempty(p)
        t = linspace(0, 10, 1000).';
        return;
    end
    stableReal = real(p(real(p) < -1e-8));
    if isempty(stableReal)
        horizon = 10;
    else
        horizon = max(10, 8 / min(abs(stableReal)));
    end
    horizon = min(horizon, 1e4);
    t = linspace(0, horizon, 1000).';
end


function localPrintResidues(num, den)
    try
        localPrintResidueExpansion(num, den, 'impuls', 'H(s)');
        localPrintResidueExpansion(num, conv(den, [1 0]), 'treaptă', 'H(s)/s');
        localPrintResidueExpansion(num, conv(den, [1 0 0]), 'rampă', 'H(s)/s^2');
        fprintf('Regula Laplace inversă: r_q/(s-p)^q -> r_q*t^(q-1)*exp(p*t)/(q-1)!.\n');
    catch ME
        fprintf('Derivarea prin fracții simple nu este disponibilă: %s\n', ME.message);
    end
end


function localPrintResidueExpansion(num, den, responseName, transformName)
    [r, p, k] = residue(num, den);
    fprintf('Descompunerea în fracții simple pentru răspunsul %s, transformata %s:\n', responseName, transformName);
    i = 1;
    while i <= numel(r)
        j = i;
        while j < numel(p) && abs(p(j + 1) - p(i)) < 1e-7
            j = j + 1;
        end
        for q = 1:(j - i + 1)
            coefficient = r(i + q - 1);
            fprintf('  Termul %s: %s/(s - (%s))^%d -> %s*t^%d*exp((%s)*t)/%d!\n', ...
                responseName, localNumberString(coefficient), localNumberString(p(i)), q, ...
                localNumberString(coefficient), q - 1, localNumberString(p(i)), q - 1);
        end
        i = j + 1;
    end
    if ~isempty(k)
        fprintf('  Term polinomial direct: %s\n', localNumberList(k));
    end
end


function result = localAnalyzeSteadyStateError(sys, name, options)
    G = tf(sys);
    [num, den] = tfdata(G, 'v');
    sOperator = tf([1 0], 1);
    kp = dcgain(G);
    kv = dcgain(sOperator * G);
    ka = dcgain(sOperator * sOperator * G);
    closedLoopDen = localTrimLeadingZeros(localPolySubtract(den, -num));
    closedLoopPoles = roots(closedLoopDen);
    tol = 1e-7;
    closedLoopStable = all(real(closedLoopPoles) < -tol);
    if closedLoopStable
        eStep = localErrorFromConstant(kp, 'step');
        eRamp = localErrorFromVelocity(kv);
        eParabola = localErrorFromVelocity(ka);
    else
        eStep = NaN;
        eRamp = Inf;
        eParabola = Inf;
    end
    poles = pole(G);
    systemType = sum(abs(poles) < 1e-7);
    result = struct('systemType', systemType, 'kp', kp, 'kv', kv, 'ka', ka, ...
        'stepError', eStep, 'rampError', eRamp, 'parabolicError', eParabola, ...
        'closedLoopDenominator', closedLoopDen, 'closedLoopPoles', closedLoopPoles, ...
        'closedLoopStable', closedLoopStable);

    localHeader('4. EROARE STAȚIONARĂ', name);
    fprintf('Tipul sistemului: %d (pol(i) integrator(i) la s = 0).\n', systemType);
    fprintf('Pentru reacție unitară negativă: D_cl(s) = D(s) + N(s) = %s.\n', ...
        localPolyString(closedLoopDen));
    fprintf('Polii buclei închise: %s.\n', localComplexList(closedLoopPoles));
    if options.steps
        fprintf('Folosind teorema valorii finale, Kp = lim(s->0) H(s),\n');
        fprintf('Kv = lim(s->0) sH(s), Ka = lim(s->0) s^2H(s).\n');
        fprintf('Pentru reacție unitară: e_treaptă = 1/(1+Kp), e_rampă = 1/Kv, e_parabolică = 1/Ka;\n');
        fprintf('formulele sunt aplicabile numai dacă bucla închisă este stabilă.\n');
        fprintf('Prin înlocuire rezultă: Kp = %s, Kv = %s, Ka = %s.\n', ...
            localNumberString(kp), localNumberString(kv), localNumberString(ka));
    end
    fprintf('Kp = %s, Kv = %s, Ka = %s\n', localNumberString(kp), ...
        localNumberString(kv), localNumberString(ka));
    if closedLoopStable
        fprintf('Eroare la treaptă unitară: %s\n', localNumberString(eStep));
        fprintf('Eroare la rampă unitară: %s\n', localNumberString(eRamp));
        fprintf('Eroare la parabolă unitară: %s\n', localNumberString(eParabola));
    else
        fprintf('Bucla închisă este instabilă; eroarea nu converge la o valoare staționară finită.\n');
        fprintf('Eroare la treaptă unitară: nedefinită (nu se poate aplica teorema valorii finale).\n');
        fprintf('Eroare la rampă unitară: Inf (divergență).\n');
        fprintf('Eroare la parabolă unitară: Inf (divergență).\n');
    end
end


function value = localErrorFromConstant(kp, ~)
    if isinf(kp) && kp > 0
        value = 0;
    elseif isnan(kp)
        value = NaN;
    else
        value = 1 / (1 + kp);
    end
end


function value = localErrorFromVelocity(k)
    if isinf(k) && k > 0
        value = 0;
    elseif abs(k) < 1e-12
        value = Inf;
    else
        value = 1 / k;
    end
end


function result = localAnalyzePerformance(sys, name, options)
    G = tf(sys);
    [num, den] = tfdata(G, 'v');
    order = numel(den) - 1;
    result = struct('order', order);
    localHeader('5. PERFORMANȚE ÎN DOMENIUL TIMPULUI', name);
    if order == 0
        result.conclusion = 'Câștig static: nu există răspuns tranzitoriu; stabil dacă este finit.';
        fprintf('Ordin 0: câștig static %s; nu se aplică indicatori tranzitorii.\n', localNumberString(dcgain(G)));
        return;
    end

    t = localTimeVector(G);
    try
        [y, tout] = step(G, t);
        info = stepinfo(y, tout);
        result.stepInfo = info;
        fprintf('Timp de creștere = %s s, timp de stabilizare = %s s, suprareglaj = %s %%\n', ...
            localNumberString(info.RiseTime), localNumberString(info.SettlingTime), ...
            localNumberString(info.Overshoot));
        if options.steps
            fprintf('Indicatorii treptei se calculează din y(t): timp de creștere 10-90%%, bandă de stabilizare 2%%\n');
            fprintf('și suprareglaj = 100*(max(y)-y_final)/abs(y_final).\n');
            fprintf('Valoarea finală eșantionată utilizată: y_final = %s.\n', localNumberString(y(end)));
        end
    catch ME
        result.stepInfoError = ME.message;
        fprintf('Indicatorii răspunsului la treaptă nu sunt disponibili: %s\n', ME.message);
    end

    if order == 1 && numel(num) <= 1
        tau = den(1) / den(2);
        k = num(end) / den(end);
        result.timeConstant = tau;
        result.staticGain = k;
        if options.steps
            fprintf('Numitor de ordinul întâi: %s = s + 1/tau după normalizare.\n', ...
                localPolyString(den));
            fprintf('tau = a0/a1 = %s/%s = %s s; K = N(0)/D(0) = %s.\n', ...
                localNumberString(den(1)), localNumberString(den(2)), ...
                localNumberString(tau), localNumberString(k));
        end
        fprintf('Formă de ordinul întâi: tau = %s s, K = %s, estimarea stabilizării la 2%% = %s s.\n', ...
            localNumberString(tau), localNumberString(k), localNumberString(4 * tau));
    elseif order == 2
        poles = pole(G);
        wn = abs(poles(1));
        zeta = -real(poles(1)) / max(wn, eps);
        result.naturalFrequency = wn;
        result.dampingRatio = zeta;
        if options.steps
            fprintf('Ecuația caracteristică de ordinul al doilea: D(s) = %s = 0.\n', localPolyString(den));
            fprintf('wn = |p| = %s rad/s; zeta = -Re(p)/wn = %s.\n', ...
                localNumberString(wn), localNumberString(zeta));
        end
        fprintf('Parametri de ordinul al doilea: wn = %s rad/s, zeta = %s.\n', ...
            localNumberString(wn), localNumberString(zeta));
        if zeta > 0 && zeta < 1
            fprintf('Estimare pentru amortizare subcritică: suprareglaj = %s %% și timp de vârf = %s s.\n', ...
                localNumberString(100 * exp(-pi * zeta / sqrt(1 - zeta^2))), ...
                localNumberString(pi / (wn * sqrt(1 - zeta^2))));
        end
    else
        fprintf('Sistem general de ordinul %d: indicatorii numerici ai treptei sunt raportați mai sus.\n', order);
    end
    if options.plot %#ok<INUSD>
        % Secțiunea răspunsului în timp gestionează figura combinată a răspunsurilor.
    end
end


function result = localAnalyzeFrequency(sys, name, options)
    G = tf(sys);
    result = struct();
    localHeader('6. RĂSPUNS ÎN FRECVENȚĂ', name);
    result.dcGain = dcgain(G);
    result.dcMagnitude = abs(result.dcGain);
    fprintf('Câștigul la curent continuu H(0) = %s; |H(0)| = %s\n', ...
        localNumberString(result.dcGain), localNumberString(result.dcMagnitude));
    if options.steps
        fprintf('Înlocuirea în frecvență: H(jw) = N(jw)/D(jw); modulul = abs(H(jw)); faza = angle(H(jw)).\n');
        sampleW = [0.1 1 10];
        sampleH = squeeze(freqresp(G, sampleW));
        for i = 1:numel(sampleW)
            fprintf('  w = %s: H(jw) = %s, |H| = %s, faza = %s grade.\n', ...
                localNumberString(sampleW(i)), localNumberString(sampleH(i)), ...
                localNumberString(abs(sampleH(i))), localNumberString(angle(sampleH(i)) * 180 / pi));
        end
    end
    try
        [GM, PM, Wcg, Wcp] = margin(G);
        result.gainMargin = GM;
        result.phaseMargin = PM;
        result.gainCrossFrequency = Wcg;
        result.phaseCrossFrequency = Wcp;
        fprintf('Rezerva de câștig = %s (%s dB) la %s rad/s.\n', ...
            localNumberString(GM), localNumberString(20 * log10(GM)), localNumberString(Wcg));
        fprintf('Rezerva de fază = %s grade la %s rad/s.\n', ...
            localNumberString(PM), localNumberString(Wcp));
    catch ME
        result.marginError = ME.message;
        fprintf('Rezervele de stabilitate nu sunt disponibile: %s\n', ME.message);
    end

    if options.plot
        try
            figure('Name', [name ' - Bode']);
            margin(G); grid on; title(['Diagrama Bode și rezervele de stabilitate: ' name]);
        catch ME
            warning('TS_Helper_SuperCommand:BodePlot', 'Graficul Bode nu este disponibil: %s', ME.message);
        end
        try
            figure('Name', [name ' - Nyquist']);
            nyquist(G); grid on; title(['Diagrama Nyquist: ' name]);
        catch ME
            warning('TS_Helper_SuperCommand:NyquistPlot', 'Graficul Nyquist nu este disponibil: %s', ME.message);
        end
    end
end


function result = localAnalyzeRootLocus(sys, name, options)
    G = tf(sys);
    [num, den] = tfdata(G, 'v');
    p = pole(G);
    z = zero(G);
    result = struct('poles', p, 'zeros', z);
    localHeader('7. LOCUL RĂDĂCINILOR', name);
    fprintf('Ramuri: %d; poli în buclă deschisă: %d; zerouri finite: %d.\n', ...
        numel(p), numel(p), numel(z));
    if numel(p) > numel(z)
        q = numel(p) - numel(z);
        centroid = (sum(real(p)) - sum(real(z))) / q;
        angles = (2 * (0:(q - 1)) + 1) * 180 / q;
        result.asymptoteCentroid = centroid;
        result.asymptoteAngles = angles;
        fprintf('Centroidul asimptotelor = %s; unghiuri = %s grade.\n', ...
            localNumberString(centroid), localNumberList(angles));
    else
        result.asymptoteCentroid = [];
        result.asymptoteAngles = [];
        fprintf('Nicio ramură nu merge la infinit (numărul polilor <= numărul zerourilor).\n');
    end

    if numel(num) <= numel(den)
        numPad = [zeros(1, numel(den) - numel(num)), num];
        breakPoly = localPolySubtract(conv(polyder(den), numPad), ...
            conv(den, polyder(numPad)));
        breakPoints = roots(localTrimLeadingZeros(breakPoly));
        breakPoints = breakPoints(abs(imag(breakPoints)) < 1e-7);
        validBreakPoints = [];
        validBreakGains = [];
        for i = 1:numel(breakPoints)
            numeratorAtPoint = polyval(numPad, breakPoints(i));
            if abs(numeratorAtPoint) < 1e-10
                continue;
            end
            gain = -polyval(den, breakPoints(i)) / numeratorAtPoint;
            if abs(imag(gain)) < 1e-7 && real(gain) >= -1e-7
                validBreakPoints(end + 1) = real(breakPoints(i)); %#ok<AGROW>
                validBreakGains(end + 1) = real(gain); %#ok<AGROW>
            end
        end
        result.breakawayPoints = breakPoints;
        result.validBreakawayPoints = validBreakPoints;
        result.validBreakawayGains = validBreakGains;
        if options.steps
            fprintf('Ecuația punctelor de desprindere: d(-D/N)/ds = -(D''N - DN'')/N^2 = 0.\n');
            fprintf('După alinierea coeficienților Np = %s, candidații rezolvă D''Np - DNp'' = %s = 0.\n', ...
                localPolyString(numPad), localPolyString(breakPoly));
        end
        fprintf('Candidați algebrici pentru desprindere/intrare pe axa reală: %s\n', localComplexList(breakPoints));
        fprintf('Candidați validați pentru K >= 0: %s\n', localComplexList(validBreakPoints));
    else
        result.breakawayPoints = [];
        fprintf('Locul rădăcinilor a fost omis: funcția de transfer este improprie.\n');
    end

    exactCrossings = localImaginaryAxisCrossings(num, den);
    result.imaginaryAxisCrossings = exactCrossings;
    if isempty(exactCrossings)
        fprintf('Traversări exacte ale axei imaginare pentru K >= 0: niciuna.\n');
    else
        for i = 1:size(exactCrossings, 1)
            fprintf('Traversare exactă a axei imaginare: K = %s, pol = %s.\n', ...
                localNumberString(exactCrossings(i, 1)), ...
                localNumberString(exactCrossings(i, 2)));
        end
    end

    try
        [locus, gains] = rlocus(G);
        result.locus = locus;
        result.gains = gains;
        [minReal, linearIndex] = min(abs(real(locus(:)))); %#ok<ASGLU>
        [branchIndex, gainIndex] = ind2sub(size(locus), linearIndex);
        result.imaginaryAxisCandidate = struct('gain', gains(gainIndex), ...
            'pole', locus(branchIndex, gainIndex), 'realDistance', minReal);
        fprintf('Cea mai apropiată traversare eșantionată a axei imaginare (orientativ): K = %s, pol = %s.\n', ...
            localNumberString(gains(gainIndex)), localNumberString(locus(branchIndex, gainIndex)));
    catch ME
        result.rlocusError = ME.message;
        fprintf('Datele locului rădăcinilor nu sunt disponibile: %s\n', ME.message);
    end

    if options.plot
        try
            figure('Name', [name ' - Locul rădăcinilor']);
            rlocus(G); grid on; title(['Locul rădăcinilor: ' name]);
        catch ME
            warning('TS_Helper_SuperCommand:RootLocusPlot', ...
                'Graficul locului rădăcinilor nu este disponibil: %s', ME.message);
        end
    end
end


function result = localAnalyzeStateSpace(sys, name, options)
    G = tf(sys);
    [A, B, C, D] = ssdata(ss(G));
    n = size(A, 1);
    if n == 0
        result = struct('A', A, 'B', B, 'C', C, 'D', D, ...
            'controllable', true, 'observable', true, 'minimal', true);
        localHeader('8. PROPRIETĂȚI ÎN SPAȚIUL DE STARE', name);
        fprintf('Sistem static: controlabilitatea și observabilitatea sunt satisfăcute în mod vid.\n');
        return;
    end
    Qc = localControllabilityMatrix(A, B);
    Qo = localObservabilityMatrix(A, C);
    rankQc = rank(Qc);
    rankQo = rank(Qo);
    result = struct('A', A, 'B', B, 'C', C, 'D', D, 'controllabilityMatrix', Qc, ...
        'observabilityMatrix', Qo, 'controllabilityRank', rankQc, ...
        'observabilityRank', rankQo, 'controllable', rankQc == n, ...
        'observable', rankQo == n, 'minimal', rankQc == n && rankQo == n);

    localHeader('8. PROPRIETĂȚI ÎN SPAȚIUL DE STARE', name);
    fprintf('A =\n%s\n', localMatrixString(A));
    fprintf('B =\n%s\n', localMatrixString(B));
    fprintf('C =\n%s\n', localMatrixString(C));
    fprintf('D =\n%s\n', localMatrixString(D));
    fprintf('Ecuațiile de stare: x_dot = A*x + B*u; y = C*x + D*u.\n');
    if options.steps
        fprintf('Calculul controlabilității: Qc = [B, A*B');
        if n > 2
            fprintf(', A^2*B, ..., A^%d*B', n - 1);
        elseif n == 2
            fprintf(', A*B');
        end
        fprintf('].\n');
        fprintf('Calculul observabilității: Qo = [C; C*A');
        if n > 2
            fprintf('; C*A^2; ...; C*A^%d].\n', n - 1);
        elseif n == 2
            fprintf('; C*A].\n');
        else
            fprintf('].\n');
        end
        fprintf('Ranguri: rang(Qc) = %d și rang(Qo) = %d; comparați fiecare cu n = %d.\n', ...
            rankQc, rankQo, n);
    end
    fprintf('Qc = [B AB ... A^(n-1)B], rang(Qc) = %d/%d -> %s.\n', ...
        rankQc, n, localYesNo(rankQc == n));
    fprintf('Qo = [C; CA; ...; CA^(n-1)], rang(Qo) = %d/%d -> %s.\n', ...
        rankQo, n, localYesNo(rankQo == n));
    fprintf('Realizarea este %s.\n', ternary(result.minimal, 'minimală', 'neminimală'));
end


function result = localAnalyzeTfToStateSpace(sys, name, options)
    G = tf(sys);
    [num, den] = tfdata(G, 'v');
    [A, B, C, D] = tf2ss(num, den);
    [numRoundTrip, denRoundTrip] = ss2tf(A, B, C, D);
    roundTripError = norm(localPadPoly(num, numRoundTrip), 2) + ...
        norm(localPadPoly(den, denRoundTrip), 2);
    result = struct('A', A, 'B', B, 'C', C, 'D', D, ...
        'roundTripNumerator', numRoundTrip, 'roundTripDenominator', denRoundTrip, ...
        'roundTripError', roundTripError);
    localHeader('9. CONVERSIE FT-SPAȚIU DE STARE', name);
    fprintf('Realizare companion controlabilă obținută cu tf2ss:\n');
    fprintf('A =\n%s\n', localMatrixString(A));
    fprintf('B =\n%s\n', localMatrixString(B));
    fprintf('C =\n%s\n', localMatrixString(C));
    fprintf('D =\n%s\n', localMatrixString(D));
    fprintf('Numărătorul ss2tf după conversia dus-întors: %s\n', localNumberList(numRoundTrip));
    fprintf('Numitorul ss2tf după conversia dus-întors: %s\n', localNumberList(denRoundTrip));
    fprintf('Norma erorii coeficienților după conversia dus-întors: %s.\n', localNumberString(roundTripError));
    fprintf('Identitatea conversiei verificată: C*(sI-A)^(-1)*B + D = N(s)/D(s).\n');
    if options.steps
        fprintf('Calculul funcției de transfer în spațiul de stare este H(s) = C*inv(sI-A)*B + D.\n');
        fprintf('tf2ss construiește A,B,C,D; ss2tf reconstruiește și compară ambele polinoame.\n');
    end
end


function result = localAnalyzeOperatingRegimes(sys, name, options)
    G = tf(sys);
    poles = pole(G);
    tol = 1e-7;
    regime = localClassifyPoleRegime(poles, tol);
    result = struct('poles', poles, 'regime', regime, ...
        'isStable', all(real(poles) < -tol), ...
        'isMarginal', all(real(poles) <= tol) && any(abs(real(poles)) <= tol));

    localHeader('10. REGIMURI DE FUNCȚIONARE', name);
    fprintf('Regimul determinat din poli: %s.\n', regime);
    if isempty(poles)
        fprintf('Sistem static: nu există moduri dinamice.\n');
    else
        fprintf('Poli: %s.\n', localComplexList(poles));
        dominantPole = poles(find(real(poles) == max(real(poles)), 1, 'first'));
        fprintf('Mod dominant (cel mai apropiat de axa imaginară): %s.\n', ...
            localNumberString(dominantPole));
    end
    if options.steps
        fprintf(['Reguli: Re(p)<0 pentru toți polii -> stabil; poli pe axa imaginară ', ...
            'fără poli în dreapta -> marginal; cel puțin un Re(p)>0 -> instabil.\n']);
    end
end


function result = localAnalyzeModesByGain(sys, name, options)
    G = tf(sys);
    [num, den] = tfdata(G, 'v');
    targetLength = max(numel(num), numel(den));
    numPad = [zeros(1, targetLength - numel(num)), num];
    denPad = [zeros(1, targetLength - numel(den)), den];
    crossings = localImaginaryAxisCrossings(num, den);
    crossingGains = real(crossings(:, 1)).';
    kValues = unique([0, 0.1, 0.5, 0.6, 1, 2, 5, 10, crossingGains]);
    kValues = kValues(isfinite(kValues) & kValues >= 0);
    kValues = sort(kValues);
    polesByGain = cell(size(kValues));
    regimes = cell(size(kValues));
    characteristicPolynomials = cell(size(kValues));
    tol = 1e-7;

    localHeader('11. MODURI ÎN FUNCȚIE DE K', name);
    fprintf('Se analizează polii lui D(s) + K*N(s) pentru K >= 0.\n');
    for i = 1:numel(kValues)
        characteristic = localTrimLeadingZeros(denPad + kValues(i) * numPad);
        closedPoles = roots(characteristic);
        polesByGain{i} = closedPoles;
        regimes{i} = localClassifyPoleRegime(closedPoles, tol);
        characteristicPolynomials{i} = characteristic;
        fprintf('K = %s: poli = %s; regim = %s.\n', localNumberString(kValues(i)), ...
            localComplexList(closedPoles), regimes{i});
    end
    result = struct('kValues', kValues, 'polesByGain', {polesByGain}, ...
        'regimes', {regimes}, 'characteristicPolynomials', {characteristicPolynomials}, ...
        'imaginaryAxisCrossings', crossings);
    if options.steps
        fprintf('Valorile speciale de K includ traversările exacte ale axei imaginare, dacă există.\n');
        fprintf('Un mod este oscilatoriu când Im(p) ~= 0; stabilitatea este decisă de Re(p).\n');
    end
end


function result = localAnalyzeSensitivity(sys, name, options)
    G = tf(sys);
    one = tf(1, 1);
    sensitivity = feedback(one, G);
    complementary = feedback(G, one);
    w = logspace(-3, 3, 1000);
    sResponse = squeeze(freqresp(sensitivity, w));
    tResponse = squeeze(freqresp(complementary, w));
    identityResponse = squeeze(freqresp(sensitivity + complementary - one, w));
    result = struct('sensitivity', sensitivity, ...
        'complementarySensitivity', complementary, ...
        'frequency', w, 'sensitivityMagnitude', abs(sResponse), ...
        'complementaryMagnitude', abs(tResponse), ...
        'maximumSensitivity', max(abs(sResponse)), ...
        'maximumComplementarySensitivity', max(abs(tResponse)), ...
        'identityError', max(abs(identityResponse)));

    localHeader('12. SENSIBILITATE', name);
    fprintf('Sensibilitatea S(s) = 1/(1+H(s)) = %s.\n', localSystemDescription(sensitivity));
    fprintf('Sensibilitatea complementară T(s) = H(s)/(1+H(s)) = %s.\n', ...
        localSystemDescription(complementary));
    fprintf('|S(0)| = %s; |T(0)| = %s.\n', localNumberString(abs(dcgain(sensitivity))), ...
        localNumberString(abs(dcgain(complementary))));
    fprintf('Maximul eșantionat: M_s = %s, M_t = %s; eroarea S+T=1 = %s.\n', ...
        localNumberString(result.maximumSensitivity), ...
        localNumberString(result.maximumComplementarySensitivity), ...
        localNumberString(result.identityError));
    if options.steps
        fprintf('S atenuează perturbațiile și variațiile parametrilor; T descrie transmiterea referinței și a zgomotului de măsurare.\n');
        fprintf('Identitatea verificată numeric: S(s) + T(s) = 1.\n');
    end
    if options.plot
        try
            figure('Name', [name ' - Sensibilitate']);
            bodemag(sensitivity, complementary); grid on;
            title(['Sensibilitatea S și T: ' name]);
            legend('S(s)', 'T(s)', 'Location', 'best');
        catch ME
            warning('TS_Helper_SuperCommand:SensitivityPlot', ...
                'Graficul sensibilității nu este disponibil: %s', ME.message);
        end
    end
end


function regime = localClassifyPoleRegime(poles, tol)
    if isempty(poles)
        regime = 'static';
    elseif any(real(poles) > tol)
        regime = 'instabil';
    elseif any(abs(real(poles)) <= tol)
        regime = 'marginal (poli pe axa imaginară)';
    elseif any(abs(imag(poles)) > tol)
        regime = 'stabil oscilatoriu amortizat';
    else
        regime = 'stabil aperiodic';
    end
end


function Qc = localControllabilityMatrix(A, B)
    n = size(A, 1);
    Qc = B;
    for k = 1:(n - 1)
        Qc = [Qc, A^k * B]; %#ok<AGROW>
    end
end


function Qo = localObservabilityMatrix(A, C)
    n = size(A, 1);
    Qo = C;
    for k = 1:(n - 1)
        Qo = [Qo; C * A^k]; %#ok<AGROW>
    end
end


function padded = localPadPoly(a, b)
    target = max(numel(a), numel(b));
    padded = [zeros(1, target - numel(a)), a] - [zeros(1, target - numel(b)), b];
end


function out = localPolySubtract(a, b)
    target = max(numel(a), numel(b));
    out = [zeros(1, target - numel(a)), a] - [zeros(1, target - numel(b)), b];
end


function crossings = localImaginaryAxisCrossings(num, den)
    % Rezolvă D(jw) + K*N(jw) = 0 pentru K >= 0, fără eșantionare rlocus.
    crossings = zeros(0, 2);
    num = localTrimLeadingZeros(num);
    den = localTrimLeadingZeros(den);

    if numel(num) >= 1 && abs(num(end)) > 1e-12
        gainZero = -den(end) / num(end);
        if isfinite(gainZero) && abs(imag(gainZero)) < 1e-8 && real(gainZero) >= -1e-8
            crossings(end + 1, :) = [real(gainZero), 0]; %#ok<AGROW>
        end
    end

    numEven = localParityPolynomial(num, false);
    numOdd = localParityPolynomial(num, true);
    denEven = localParityPolynomial(den, false);
    denOdd = localParityPolynomial(den, true);
    elimination = localPolySubtract(conv(denEven, numOdd), conv(denOdd, numEven));
    elimination = localTrimLeadingZeros(elimination);
    if numel(elimination) <= 1 && abs(elimination(1)) < 1e-12
        return;
    end

    xCandidates = roots(elimination);
    for i = 1:numel(xCandidates)
        xValue = xCandidates(i);
        if abs(imag(xValue)) > 1e-7 || real(xValue) <= 1e-8
            continue;
        end
        omega = sqrt(real(xValue));
        pole = 1i * omega;
        numeratorValue = polyval(num, pole);
        if abs(numeratorValue) < 1e-10
            continue;
        end
        gain = -polyval(den, pole) / numeratorValue;
        residual = polyval(den, pole) + gain * numeratorValue;
        if abs(imag(gain)) < 1e-7 && real(gain) >= -1e-7 && ...
                abs(residual) < 1e-6 * (1 + abs(polyval(den, pole)))
            if isempty(crossings) || all(abs(crossings(:, 1) - real(gain)) > 1e-6)
                crossings(end + 1, :) = [real(gain), pole]; %#ok<AGROW>
            end
        end
    end
end


function values = localParityPolynomial(coeffs, odd)
    degree = numel(coeffs) - 1;
    firstPower = double(odd);
    maxQ = floor((degree - firstPower) / 2);
    if maxQ < 0
        values = 0;
        return;
    end
    values = zeros(1, maxQ + 1);
    for power = firstPower:2:degree
        q = (power - firstPower) / 2;
        coefficientIndex = degree - power + 1;
        values(maxQ - q + 1) = coeffs(coefficientIndex) * (-1)^q;
    end
    values = localTrimLeadingZeros(values);
end


function values = localTrimLeadingZeros(values)
    values = values(:).';
    if isempty(values)
        values = 0;
        return;
    end
    first = find(abs(values) > 1e-12, 1, 'first');
    if isempty(first)
        values = 0;
    else
        values = values(first:end);
    end
end


function text = localPolyString(coeffs, varargin)
    coeffs = localTrimLeadingZeros(coeffs);
    if isempty(coeffs)
        text = '0';
        return;
    end
    order = numel(coeffs) - 1;
    terms = {};
    for i = 1:numel(coeffs)
        c = coeffs(i);
        power = order - i + 1;
        if abs(c) < 1e-12
            continue;
        end
        if abs(imag(c)) < 1e-12
            negative = real(c) < 0;
            term = localMonomialString(abs(real(c)), power, varargin{:});
            if isempty(terms)
                if negative
                    term = ['-' term];
                end
            elseif negative
                term = [' - ' term];
            else
                term = [' + ' term];
            end
        else
            term = localMonomialString(c, power, varargin{:});
            if isempty(terms)
                term = ['(' term ')'];
            else
                term = [' + (' term ')'];
            end
        end
        terms{end + 1} = term; %#ok<AGROW>
    end
    if isempty(terms)
        text = '0';
    else
        text = strjoin(terms, '');
    end
end


function text = localComplexList(values)
    if isempty(values)
        text = 'niciunul';
        return;
    end
    parts = cell(1, numel(values));
    for i = 1:numel(values)
        parts{i} = localNumberString(values(i));
    end
    text = strjoin(parts, ', ');
end


function text = localNumberList(values)
    values = values(:).';
    if isempty(values)
        text = '[]';
        return;
    end
    parts = cell(1, numel(values));
    for i = 1:numel(values)
        parts{i} = localNumberString(values(i));
    end
    text = ['[', strjoin(parts, ', '), ']'];
end


function text = localMatrixString(matrix)
    if isempty(matrix)
        text = '[]';
        return;
    end
    rows = cell(1, size(matrix, 1));
    for i = 1:size(matrix, 1)
        rows{i} = localNumberList(matrix(i, :));
    end
    text = strjoin(rows, sprintf('\n'));
end


function text = localNumberString(value, varargin)
    if isempty(value)
        text = '[]';
    elseif isinf(value)
        if value > 0, text = 'Inf'; else, text = '-Inf'; end
    elseif isnan(value)
        text = 'NaN';
    elseif abs(imag(value)) < 1e-10
        text = localRealNumberString(real(value), varargin{:});
    else
        realPart = real(value);
        imaginaryPart = imag(value);
        imaginaryText = localRealNumberString(abs(imaginaryPart), varargin{:});
        if abs(realPart) < 1e-12
            if abs(abs(imaginaryPart) - 1) < 1e-12
                imaginaryText = 'i';
            else
                imaginaryText = [imaginaryText 'i'];
            end
            if imaginaryPart < 0
                text = ['-' imaginaryText];
            else
                text = imaginaryText;
            end
        else
            realText = localRealNumberString(realPart, varargin{:});
            if abs(abs(imaginaryPart) - 1) < 1e-12
                imaginaryText = 'i';
            else
                imaginaryText = [imaginaryText 'i'];
            end
            if imaginaryPart < 0
                text = [realText ' - ' imaginaryText];
            else
                text = [realText ' + ' imaginaryText];
            end
        end
    end
end


function text = localRealNumberString(value, varargin)
    tolerance = 1e-10;
    maxDenominator = 1000;
    if numel(varargin) >= 1
        tolerance = varargin{1};
    end
    if numel(varargin) >= 2
        maxDenominator = varargin{2};
    end
    if abs(value) < 1e-12
        text = '0';
        return;
    end
    [fraction, ~, accepted] = localRealRationalApproximation(value, tolerance, maxDenominator);
    if accepted && abs(fraction - round(fraction)) < 1e-12
        text = sprintf('%.0f', fraction);
    elseif accepted
        [numerator, denominator] = rat(fraction, 1e-12);
        numerator = round(numerator);
        denominator = round(denominator);
        if denominator == 1
            text = sprintf('%.0f', numerator);
        else
            text = sprintf('%d/%d', numerator, denominator);
        end
    else
        text = sprintf('%.10g', value);
    end
end


function text = localMonomialString(coefficient, power, varargin)
    if power == 0
        text = localNumberString(coefficient, varargin{:});
    elseif abs(coefficient - 1) < 1e-12
        if power == 1
            text = 's';
        else
            text = sprintf('s^%d', power);
        end
    elseif power == 1
        text = sprintf('(%s)*s', localNumberString(coefficient, varargin{:}));
    else
        text = sprintf('(%s)*s^%d', localNumberString(coefficient, varargin{:}), power);
    end
end


function localHeader(titleText, name)
    fprintf('\n--- %s: %s ---\n', titleText, name);
end


function text = localYesNo(value)
    if value, text = 'da'; else, text = 'nu'; end
end


function value = ternary(condition, whenTrue, whenFalse)
    if condition, value = whenTrue; else, value = whenFalse; end
end