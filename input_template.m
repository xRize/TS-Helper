%% ========================================================================
%% INPUT TEMPLATE - TS_Helper
%% Template MATLAB compatibil pentru definirea sistemelor
%% ========================================================================
%% Acest fisier poate fi executat direct in MATLAB.
%% TS_Helper il parseaza si ruleaza AUTOMAT toate analizele aplicabile.
%%
%% INSTRUCTIUNI:
%%   1. Definiti unul sau mai multe sisteme folosind tf(), ss(), zpk()
%%   2. Folositi conexiuni daca e nevoie: series(), parallel(), feedback()
%%   3. Rulati: python main.py input_template.m
%%   4. Aplicatia genereaza automat: poli-zerouri, stabilitate, raspuns
%%      la treapta/impuls/rampa, eroare stationara, performante, Bode,
%%      Nyquist, Root Locus, controlabilitate/observabilitate, FCC/FCO
%%
%% CONVENTII:
%%   - Vectorii de coeficienti sunt in ordine descrescatoare a puterilor lui s
%%     Exemplu: [1 3 2] reprezinta s^2 + 3s + 2
%%   - Matricele se definesc cu spatiu intre elemente si ; intre linii
%%   - Comentariile incep cu % si sunt ignorate de parser
%% ========================================================================

clear all; close all; clc;

%% ========================================================================
%% 1. DEFINIREA FUNCTIILOR DE TRANSFER - tf(numarator, numitor)
%% ========================================================================

% Exemplu 1: H(s) = (2s + 1) / (s^2 + 5s + 6)
H1 = tf([2 1], [1 5 6]);

% Exemplu 2: Sistem de ordin II standard (oscilant amortizat)
H2 = tf([25], [1 4 25]);

% Exemplu 3: Hdes(s) = k / (s^2 + 4s - 5) — sistem instabil
Hdes = tf([-1 2], [1 9 23 15]);

%% ========================================================================
%% 2. INMULTIREA POLINOAMELOR - conv()
%% ========================================================================

% Exemplu: numitor = (s+1)(s+2)(s+3)
H4 = tf([1], conv([1 1], conv([1 2], [1 3])));

%% ========================================================================
%% 3. DEFINIREA SISTEMELOR IN SPATIUL STARILOR - ss(A, B, C, D)
%% ========================================================================

A = [0 1; -2 -3];
B = [0; 1];
C = [1 0];
D = 0;
sys_ss = ss(A, B, C, D);

%% ========================================================================
%% 4. DEFINIREA PRIN POLI-ZEROURI-CASTIG - zpk(zerouri, poli, castig)
%% ========================================================================

% Exemplu: H(s) = 5(s+2) / (s(s+1)(s+3))
H_zpk = zpk([-2], [0 -1 -3], 5);

%% ========================================================================
%% 5. CONEXIUNI DE SISTEME
%% ========================================================================

G1 = tf(1, [1 1]);    % G1(s) = 1/(s+1)
G2 = tf(1, [1 2]);    % G2(s) = 1/(s+2)

% Conexiune serie
H_serie = series(G1, G2);

% Feedback negativ unitar
H_fb = feedback(H_serie, 1);

Handrei = tf(2, [1 2]);
