function tests = test_new_matlab_analyses
% Teste de regresie pentru regimuri, moduri în funcție de K și sensibilitate.
    tests = functiontests(localfunctions);
end


function testNewAnalysisSections(testCase)
    report = TS_Helper_SuperCommand('tf', [-1 -10], [1 6 11 6], ...
        'Plot', false, 'CheckToolbox', false, 'Steps', false);

    verifyEqual(testCase, report.status, 'complete');
    verifyTrue(testCase, isfield(report.analyses, 'operatingRegimes'));
    verifyTrue(testCase, isfield(report.analyses, 'modesByGain'));
    verifyTrue(testCase, isfield(report.analyses, 'sensitivity'));
end


function testClosedLoopCrossingAndSensitivity(testCase)
    report = TS_Helper_SuperCommand('tf', [-1 -10], [1 6 11 6], ...
        'Plot', false, 'CheckToolbox', false, 'Steps', false);

    verifyFalse(testCase, report.analyses.steadyStateError.closedLoopStable);
    crossing = report.analyses.rootLocus.imaginaryAxisCrossings;
    verifyEqual(testCase, crossing(1, 1), 0.6, 'AbsTol', 1e-10);
    verifyEqual(testCase, crossing(1, 2), 0, 'AbsTol', 1e-10);
    verifyLessThan(testCase, report.analyses.sensitivity.identityError, 1e-8);
end