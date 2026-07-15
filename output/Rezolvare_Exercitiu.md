---
title: Rezolvare Exercițiu — Teoria Sistemelor
tags: [TS, rezolvare, automatizat]
date: 2026-06-07 19:26
---

# Date de intrare

### Sistemul `H1`

$$H(s) = \frac{2 s + 1}{s^{2} + 5 s + 6}$$

### Sistemul `H2`

$$H(s) = \frac{25}{s^{2} + 4 s + 25}$$

### Sistemul `Hdes`

$$H(s) = \frac{2 - s}{s^{3} + 9 s^{2} + 23 s + 15}$$

### Sistemul `H4`

$$H(s) = \frac{1}{s^{3} + 6 s^{2} + 11 s + 6}$$

### Sistemul `sys_ss`

$$H(s) = \frac{1.0}{1.0 s^{2} + 3.0 s + 2.0}$$

### Sistemul `H_zpk`

$$H(s) = \frac{5 s + 10}{s^{3} + 4 s^{2} + 3 s}$$

### Sistemul `G1`

$$H(s) = \frac{1}{s + 1}$$

### Sistemul `G2`

$$H(s) = \frac{1}{s + 2}$$

### Sistemul `H_serie`

$$H(s) = \frac{1}{s^{2} + 3 s + 2}$$

### Sistemul `H_fb`

$$H(s) = \frac{1}{s^{2} + 3 s + 3}$$

### Sistemul `Handrei`

$$H(s) = \frac{2}{s + 2}$$

# Obiectivele analizei

Pentru fiecare sistem definit, se efectuează automat următoarele analize:

1. Analiza polilor și zerourilor
2. Analiza stabilității (Routh-Hurwitz)
3. Răspunsul la treaptă unitară (cu derivare completă)
4. Răspunsul la impuls (funcția pondere)
5. Eroarea staționară (tip sistem, constante de eroare)
6. Performanțe temporale (ζ, ωn, suprareglaj, timpi)
7. Analiza în frecvență (Bode, Nyquist)
8. Locul rădăcinilor (Root Locus)
9. Analiza în spațiul stărilor (controlabilitate, observabilitate, FCC, FCO)

# Pași de rezolvare

---
## Sistemul `H1`

### Analiza Polilor și Zerourilor — H1

> Polii sunt valorile lui $s$ pentru care numitorul funcției de transfer se anulează. Zerourile sunt valorile lui $s$ pentru care numărătorul se anulează. Polii determină stabilitatea și caracterul răspunsului, iar zerourile influențează amplitudinea componentelor.

**Pasul 1: Funcția de transfer**

$$H(s) = \frac{2 s + 1}{s^{2} + 5 s + 6}$$

**Pasul 2: Calculul polilor (rădăcinile numitorului)**

$$\text{Denominator: } s^{2} + 5 s + 6 = 0$$

$$p_{1} = -3$$

$$p_{2} = -2$$

$$p_{1} = -3$$ — real, stabil (semiplanul stâng)
$$p_{2} = -2$$ — real, stabil (semiplanul stâng)

**Pasul 3: Calculul zerourilor (rădăcinile numărătorului)**

$$\text{Numerator: } 2 s + 1 = 0$$

$$z_{1} = - \frac{1}{2}$$

**Pasul 4: Clasificarea stabilității externe (BIBO)**

**Extern stabil** (BIBO stabil) — toți polii în semiplanul stâng.

**Pasul 5: Clasificarea regimului de funcționare**

Regim: **aperiodic amortizat**.

**Concluzie:** Sistemul are 2 pol(i) și 1 zero(uri). **Extern stabil** (BIBO stabil) — toți polii în semiplanul stâng. Regim: **aperiodic amortizat**.


### Analiza Stabilității — H1

> Criteriul Routh-Hurwitz determină numărul de poli cu parte reală pozitivă (instabili) fără a calcula explicit polii. Se construiește un tabel din coeficienții polinomului caracteristic, iar numărul de schimbări de semn pe prima coloană indică numărul de poli instabili.

**Pasul 1: Polinomul caracteristic**

$$P(s) = s^{2} + 5 s + 6$$

Grad: 2. Coeficienți: ['1', '5', '6'].

**Pasul 2: Verificarea condiției necesare**

Condiție necesară îndeplinită: toți coeficienții sunt prezenți și au același semn. Se continuă cu verificarea prin tabelul Routh.

**Pasul 3: Construcția tabelului Routh-Hurwitz**

$$\begin{array}{c|cc}
s^{2} & 1 & 6 \\
s^{1} & 5 & 0 \\
s^{0} & 6 & 0 \\
\end{array}$$

**Pasul 4: Interpretarea tabelului**

Nu există schimbări de semn pe prima coloană. **Sistemul este stabil.**

**Concluzie:** Sistemul este **stabil**.


### Răspunsul la Treaptă Unitară — H1

> Răspunsul la treaptă unitară se obține calculând $$Y(s) = H(s) \cdot \frac{1}{s}$$, urmat de descompunerea în fracții parțiale și aplicarea transformatei Laplace inverse. Valoarea finală se poate verifica prin Teorema Valorii Finale: $$y(\infty) = \lim_{s \to 0} s \cdot Y(s)$$.

**Pasul 1: Funcția de transfer**

$$H(s) = \frac{2 s + 1}{s^{2} + 5 s + 6}$$

**Pasul 2: Calculul $$Y(s)$$ pentru intrare treaptă unitară $$U(s) = 1/s$$**

$$Y(s) = H(s) \cdot U(s) = \frac{2 s + 1}{s^{2} + 5 s + 6} \cdot \frac{1}{s}$$

$$Y(s) = \frac{2 s + 1}{s^{3} + 5 s^{2} + 6 s}$$

**Pasul 3: Expresia Y(s) în domeniul Laplace**

$$Y(s) = \frac{2 s + 1}{s^{3} + 5 s^{2} + 6 s}$$

**Pasul 4: Factorizarea numitorului**

$$Y(s) = \frac{2 s + 1}{s \left(s + 2\right) \left(s + 3\right)}$$

**Pasul 5: Descompunerea în fracții parțiale**

$$Y(s) = - \frac{5}{3 \left(s + 3\right)} + \frac{3}{2 \left(s + 2\right)} + \frac{1}{6 s}$$

**Pasul 6: Termenii descompunerii**

$$\text{Term: } - \frac{5}{3 \left(s + 3\right)}$$

$$\text{Term: } \frac{1}{6 s}$$

$$\text{Term: } \frac{3}{2 \left(s + 2\right)}$$

**Pasul 7: Transformata Laplace inversă**

$$y(t) = \mathcal{L}^{-1}\{- \frac{5}{3 \left(s + 3\right)} + \frac{3}{2 \left(s + 2\right)} + \frac{1}{6 s}\}$$

$$y(t) = \frac{\left(e^{3 t} + 9 e^{t} - 10\right) e^{- 3 t}}{6}$$

**Pasul 8: Verificare prin Teorema Valorii Finale**

$$y(\infty) = \lim_{s \to 0} s \cdot Y(s) = \lim_{s \to 0} \frac{2 s + 1}{s^{2} + 5 s + 6} = \frac{1}{6}$$

Valoarea finală a răspunsului la treaptă: $$y(\infty) = \frac{1}{6}$$.

**Concluzie:** Răspunsul la treaptă: $$y(t) = \frac{\left(e^{3 t} + 9 e^{t} - 10\right) e^{- 3 t}}{6}$$


### Răspunsul la Impuls (Funcția Pondere) — H1

> Răspunsul la impuls (funcția pondere) este $$h(t) = \mathcal{L}^{-1}\{H(s)\}$$. Reprezintă răspunsul sistemului la intrarea $$u(t) = \delta(t)$$, adică $$U(s) = 1$$.

**Pasul 1: Funcția de transfer**

$$H(s) = \frac{2 s + 1}{s^{2} + 5 s + 6}$$

**Pasul 2: $$Y(s) = H(s) \cdot U(s) = H(s) \cdot 1 = H(s)$$**

$$Y(s) = \frac{2 s + 1}{s^{2} + 5 s + 6}$$

**Pasul 3: Expresia H(s) în domeniul Laplace**

$$H(s) = \frac{2 s + 1}{s^{2} + 5 s + 6}$$

**Pasul 4: Factorizarea numitorului**

$$H(s) = \frac{2 s + 1}{\left(s + 2\right) \left(s + 3\right)}$$

**Pasul 5: Descompunerea în fracții parțiale**

$$H(s) = \frac{5}{s + 3} - \frac{3}{s + 2}$$

**Pasul 6: Termenii descompunerii**

$$\text{Term: } - \frac{3}{s + 2}$$

$$\text{Term: } \frac{5}{s + 3}$$

**Pasul 7: Transformata Laplace inversă**

$$h(t) = \mathcal{L}^{-1}\{\frac{5}{s + 3} - \frac{3}{s + 2}\}$$

$$h(t) = \left(5 - 3 e^{t}\right) e^{- 3 t}$$

**Concluzie:** Funcția pondere: $$h(t) = \left(5 - 3 e^{t}\right) e^{- 3 t}$$


### Eroarea Staționară — H1

> Eroarea staționară măsoară diferența dintre referință și ieșire la regim permanent. Se calculează folosind Teorema Valorii Finale: $$e_{st} = \lim_{s \to 0} \frac{s \cdot R(s)}{1 + H_{des}(s)}$$. Tipul sistemului (numărul de integratori) determină capacitatea de urmărire.

**Pasul 1: Identificarea tipului sistemului**

$$H(s) = \frac{2 s + 1}{s^{2} + 5 s + 6}$$

Sistemul are **0 integrator(i)** (pol(i) în $$s=0$$) → **Sistem de tip 0**.

**Pasul 2: Calculul constantelor de eroare**

$$k_p = \lim_{s \to 0} H(s) = \frac{1}{6}$$

$$k_v = \lim_{s \to 0} s \cdot H(s) = 0$$

$$k_a = \lim_{s \to 0} s^2 \cdot H(s) = 0$$

**Pasul 3: Eroarea staționară la treaptă unitară ($$R(s) = 1/s$$)**

$$e_{st,treapta} = \frac{1}{1 + k_p} = \frac{1}{1 + \frac{1}{6}} = \frac{6}{7}$$

Eroarea la treaptă: $$e_{st} = \frac{6}{7}$$.

**Pasul 4: Eroarea staționară la rampă unitară ($$R(s) = 1/s^2$$)**

$$e_{st,rampa} = \frac{1}{k_v} = \frac{1}{0} = \infty$$

Eroarea la rampă: $$e_{st} = \infty$$.

**Pasul 5: Eroarea staționară la parabolă ($$R(s) = 1/s^3$$)**

$$e_{st,parabola} = \frac{1}{k_a} = \frac{1}{0} = \infty$$

**Pasul 6: Rezumat erori staționare**

| Intrare | Eroare |\n|---------|--------|\n| Treaptă | $$\frac{6}{7}$$ |\n| Rampă | $$\infty$$ |\n| Parabolă | $$\infty$$ |

**Concluzie:** Sistem de **tip 0**: eroare la treaptă = $$\frac{6}{7}$$, eroare la rampă = $$\infty$$, eroare la parabolă = $$\infty$$.


### Performanțe Temporale — H1

> Performanțele temporale caracterizează comportarea sistemului la intrare treaptă: suprareglajul ($$\sigma$$), timpul de vârf ($$t_{max}$$), timpul de stabilizare ($$t_s$$), timpul de creștere ($$t_r$$). Pentru sisteme de ordin II standard, aceste mărimi depind de factorul de amortizare $$\zeta$$ și pulsația naturală $$\omega_n$$.

**Pasul 1: Funcția de transfer**

$$H(s) = \frac{2 s + 1}{s^{2} + 5 s + 6}$$

Sistem de ordin 2.

**Pasul 2: Comparare cu forma standard $$s^2 + 2\zeta\omega_n s + \omega_n^2$$**

$$\omega_n^2 = 6 \Rightarrow \omega_n = \sqrt{6} \text{ rad/s}$$

$$2\zeta\omega_n = 5 \Rightarrow \zeta = \frac{5 \sqrt{6}}{12}$$

$$k = \frac{1}{6}$$

**Pasul 3: Clasificarea regimului**

$$\zeta = \frac{5 \sqrt{6}}{12}$$

Regim: **supraamortizat (2 poli reali distincți)**.

**Concluzie:** Sistem de ordin II (supraamortizat (2 poli reali distincți)): $$\zeta = \frac{5 \sqrt{6}}{12}$$, $$\omega_n = \sqrt{6}$$ rad/s.


### Analiza în Frecvență — H1

> Analiza în frecvență studiază comportarea sistemului la intrări sinusoidale. Diagrama Bode reprezintă modulul ($$|H(j\omega)|$$ în dB) și faza ($$\angle H(j\omega)$$) în funcție de pulsație. Marginile de stabilitate (câștig și fază) indică robustețea.

**Pasul 1: Funcția de transfer în frecvență $$H(j\omega)$$**

$$H(s) = \frac{2 s + 1}{s^{2} + 5 s + 6}$$

$$H(j\omega) = \frac{2 i \omega + 1}{- \omega^{2} + 5 i \omega + 6}$$

**Pasul 2: Modulul și faza**

$$|H(j\omega)| = \frac{\sqrt{4 \omega^{6} + 53 \omega^{4} + 157 \omega^{2} + 36}}{\omega^{4} + 13 \omega^{2} + 36}$$

$$\angle H(j\omega) = \arctan\frac{\text{Im}}{\text{Re}} = \operatorname{atan}{\left(\frac{\omega \left(7 - 2 \omega^{2}\right)}{3 \left(3 \omega^{2} + 2\right)} \right)}$$

**Pasul 3: Câștiguri limită**

$$|H(j \cdot 0)| = \frac{1}{6}$$

$$|H(j \cdot \infty)| = 0$$

Câștig la frecvență joasă: $$\frac{1}{6}$$ (trece-jos).

**Pasul 4: Frecvențele de frângere**

$$\omega_{p,1} = |-3| = 3 \text{ rad/s (pol)}$$

$$\omega_{p,2} = |-2| = 2 \text{ rad/s (pol)}$$

$$\omega_{z,1} = |- \frac{1}{2}| = \frac{1}{2} \text{ rad/s (zero)}$$

La fiecare frecvență de frângere, panta diagramei Bode se modifică cu ±20 dB/dec.

**Pasul 5: Marginile de stabilitate**

Marginea de câștig ($$G_m$$) și marginea de fază ($$P_m$$) se determină din diagramele Bode. Valorile exacte sunt calculate numeric și afișate pe grafic.

**Concluzie:** Analiza în frecvență completă. Câștig static: $$\frac{1}{6}$$. Consultați diagramele Bode și Nyquist pentru detalii.


### Locul Rădăcinilor — H1

> Locul rădăcinilor (Root Locus) arată traiectoria polilor sistemului în buclă închisă pe măsură ce câștigul $$k$$ variază de la $$0$$ la $$\infty$$. Regulile de trasare: ramurile pleacă din polii buclei deschise și ajung în zerouri (sau la infinit pe asimptote).

**Pasul 1: Polii și zerourile sistemului în buclă deschisă**

$$\text{Poli } (n=2): p_{1} = -3, p_{2} = -2$$

$$\text{Zerouri } (m=1): z_{1} = - \frac{1}{2}$$

**Pasul 2: Numărul de ramuri**

$$\text{Număr ramuri} = n = 2$$

2 ramuri pleacă din poli; 1 ajung în zerouri, 1 merg la infinit.

**Pasul 3: Asimptotele locului rădăcinilor**

$$n - m = 1$$

$$\sigma_a = \frac{\sum Re(p_i) - \sum Re(z_i)}{n-m} = \frac{-5 - - \frac{1}{2}}{1} = - \frac{9}{2}$$

$$\theta_k = \frac{(2k+1) \cdot 180°}{1}: 180°$$

Centrul asimptotelor: $$\sigma_a = - \frac{9}{2}$$.

**Pasul 4: Segmente pe axa reală**

$$\text{Singularități reale: } - \frac{1}{2}, -2, -3$$

Un punct pe axa reală aparține LR dacă la dreapta sa se află un număr impar de poli și zerouri reale.

**Pasul 5: Punctele de desprindere (breakaway/break-in)**

$$\frac{d}{ds}\left(\frac{-P(s)}{Z(s)}\right) = 0$$

$$\text{Soluții: } - \frac{1}{2} + \frac{\sqrt{15}}{2}, - \frac{\sqrt{15}}{2} - \frac{1}{2}$$

Puncte reale candidate: - \frac{1}{2} + \frac{\sqrt{15}}{2}, - \frac{\sqrt{15}}{2} - \frac{1}{2}. Se verifică dacă aparțin segmentelor LR de pe axa reală.

**Pasul 6: Intersecția cu axa $$j\omega$$**

Se determină prin criteriul Routh-Hurwitz aplicat polinomului caracteristic al buclei închise, identificând valoarea lui $$k$$ pentru care un rând devine zero.

**Concluzie:** Locul rădăcinilor are 2 ramuri, pleacă din 2 poli și ajunge în 1 zerouri + 1 asimptote.


### Analiza în Spațiul Stărilor — H1

> Analiza în spațiul stărilor verifică proprietățile structurale ale sistemului: controlabilitatea (posibilitatea de a duce sistemul în orice stare prin intrare), observabilitatea (posibilitatea de a determina starea din ieșire) și minimalitatea (realizare de ordin minim, echivalentă cu controlabilitate + observabilitate simultane).

**Pasul 1: Matricele spațiului stărilor (Forma Canonică de Control)**

$$A = \left[\begin{matrix}0 & 1\\-6 & -5\end{matrix}\right]$$

$$B = \left[\begin{matrix}0\\1\end{matrix}\right]$$

$$C = \left[\begin{matrix}1 & 2\end{matrix}\right]$$

$$D = \left[\begin{matrix}0\end{matrix}\right]$$

Matricele au fost obținute prin conversia TF → FCC.

**Pasul 2: Verificarea controlabilității**

$$Q_c = [B \quad AB \quad \dots \quad A^{1}B] = \left[\begin{matrix}0 & 1\\1 & -5\end{matrix}\right]$$

$$\det(Q_c) = -1$$

$$\text{rang}(Q_c) = 2$$

rang($$Q_c$$) = 2 = 2 (ordinul sistemului). Sistemul **este controlabil**.

**Pasul 3: Verificarea observabilității**

$$Q_o = \begin{bmatrix} C \\ CA \\ \vdots \\ CA^{1} \end{bmatrix} = \left[\begin{matrix}1 & 2\\-12 & -9\end{matrix}\right]$$

$$\det(Q_o) = 15$$

$$\text{rang}(Q_o) = 2$$

rang($$Q_o$$) = 2 = 2 (ordinul sistemului). Sistemul **este observabil**.

**Pasul 4: Verificarea minimalității**

Sistemul **este minimal** (controlabil: da, observabil: da).

**Pasul 5: Forma Canonică de Control (FCC)**

$$A_{FCC} = \left[\begin{matrix}0 & 1\\-6 & -5\end{matrix}\right]$$

$$B_{FCC} = \left[\begin{matrix}0\\1\end{matrix}\right]$$

$$C_{FCC} = \left[\begin{matrix}1 & 2\end{matrix}\right]$$

$$D_{FCC} = \left[\begin{matrix}0\end{matrix}\right]$$

**Pasul 6: Forma Canonică de Observare (FCO)**

$$A_{FCO} = A_{FCC}^T = \left[\begin{matrix}0 & -6\\1 & -5\end{matrix}\right]$$

$$B_{FCO} = C_{FCC}^T = \left[\begin{matrix}1\\2\end{matrix}\right]$$

$$C_{FCO} = B_{FCC}^T = \left[\begin{matrix}0 & 1\end{matrix}\right]$$

$$D_{FCO} = \left[\begin{matrix}0\end{matrix}\right]$$

**Concluzie:** Sistemul de ordin 2 este controlabil și observabil — realizare minimală.


---
## Sistemul `H2`

### Analiza Polilor și Zerourilor — H2

> Polii sunt valorile lui $s$ pentru care numitorul funcției de transfer se anulează. Zerourile sunt valorile lui $s$ pentru care numărătorul se anulează. Polii determină stabilitatea și caracterul răspunsului, iar zerourile influențează amplitudinea componentelor.

**Pasul 1: Funcția de transfer**

$$H(s) = \frac{25}{s^{2} + 4 s + 25}$$

**Pasul 2: Calculul polilor (rădăcinile numitorului)**

$$\text{Denominator: } s^{2} + 4 s + 25 = 0$$

$$p_{1} = -2 - \sqrt{21} i$$

$$p_{2} = -2 + \sqrt{21} i$$

$$p_{1} = -2 - \sqrt{21} i$$ — complex, stabil (semiplanul stâng)
$$p_{2} = -2 + \sqrt{21} i$$ — complex, stabil (semiplanul stâng)

**Pasul 3: Calculul zerourilor**

Sistemul nu are zerouri finite.

**Pasul 4: Clasificarea stabilității externe (BIBO)**

**Extern stabil** (BIBO stabil) — toți polii în semiplanul stâng.

**Pasul 5: Clasificarea regimului de funcționare**

Regim: **oscilant amortizat**.

**Concluzie:** Sistemul are 2 pol(i) și 0 zero(uri). **Extern stabil** (BIBO stabil) — toți polii în semiplanul stâng. Regim: **oscilant amortizat**.


### Analiza Stabilității — H2

> Criteriul Routh-Hurwitz determină numărul de poli cu parte reală pozitivă (instabili) fără a calcula explicit polii. Se construiește un tabel din coeficienții polinomului caracteristic, iar numărul de schimbări de semn pe prima coloană indică numărul de poli instabili.

**Pasul 1: Polinomul caracteristic**

$$P(s) = s^{2} + 4 s + 25$$

Grad: 2. Coeficienți: ['1', '4', '25'].

**Pasul 2: Verificarea condiției necesare**

Condiție necesară îndeplinită: toți coeficienții sunt prezenți și au același semn. Se continuă cu verificarea prin tabelul Routh.

**Pasul 3: Construcția tabelului Routh-Hurwitz**

$$\begin{array}{c|cc}
s^{2} & 1 & 25 \\
s^{1} & 4 & 0 \\
s^{0} & 25 & 0 \\
\end{array}$$

**Pasul 4: Interpretarea tabelului**

Nu există schimbări de semn pe prima coloană. **Sistemul este stabil.**

**Concluzie:** Sistemul este **stabil**.


### Răspunsul la Treaptă Unitară — H2

> Răspunsul la treaptă unitară se obține calculând $$Y(s) = H(s) \cdot \frac{1}{s}$$, urmat de descompunerea în fracții parțiale și aplicarea transformatei Laplace inverse. Valoarea finală se poate verifica prin Teorema Valorii Finale: $$y(\infty) = \lim_{s \to 0} s \cdot Y(s)$$.

**Pasul 1: Funcția de transfer**

$$H(s) = \frac{25}{s^{2} + 4 s + 25}$$

**Pasul 2: Calculul $$Y(s)$$ pentru intrare treaptă unitară $$U(s) = 1/s$$**

$$Y(s) = H(s) \cdot U(s) = \frac{25}{s^{2} + 4 s + 25} \cdot \frac{1}{s}$$

$$Y(s) = \frac{25}{s^{3} + 4 s^{2} + 25 s}$$

**Pasul 3: Expresia Y(s) în domeniul Laplace**

$$Y(s) = \frac{25}{s^{3} + 4 s^{2} + 25 s}$$

**Pasul 4: Factorizarea numitorului**

$$Y(s) = \frac{25}{s \left(s^{2} + 4 s + 25\right)}$$

**Pasul 5: Descompunerea în fracții parțiale**

$$Y(s) = - \frac{s + 4}{s^{2} + 4 s + 25} + \frac{1}{s}$$

**Pasul 6: Termenii descompunerii**

$$\text{Term: } \frac{1}{s}$$

$$\text{Term: } - \frac{s + 4}{s^{2} + 4 s + 25}$$

**Pasul 7: Transformata Laplace inversă**

$$y(t) = \mathcal{L}^{-1}\{- \frac{s + 4}{s^{2} + 4 s + 25} + \frac{1}{s}\}$$

$$y(t) = \left(e^{2 t} - \frac{2 \sqrt{21} \sin{\left(\sqrt{21} t \right)}}{21} - \cos{\left(\sqrt{21} t \right)}\right) e^{- 2 t}$$

**Pasul 8: Verificare prin Teorema Valorii Finale**

$$y(\infty) = \lim_{s \to 0} s \cdot Y(s) = \lim_{s \to 0} \frac{25}{s^{2} + 4 s + 25} = 1$$

Valoarea finală a răspunsului la treaptă: $$y(\infty) = 1$$.

**Concluzie:** Răspunsul la treaptă: $$y(t) = \left(e^{2 t} - \frac{2 \sqrt{21} \sin{\left(\sqrt{21} t \right)}}{21} - \cos{\left(\sqrt{21} t \right)}\right) e^{- 2 t}$$


### Răspunsul la Impuls (Funcția Pondere) — H2

> Răspunsul la impuls (funcția pondere) este $$h(t) = \mathcal{L}^{-1}\{H(s)\}$$. Reprezintă răspunsul sistemului la intrarea $$u(t) = \delta(t)$$, adică $$U(s) = 1$$.

**Pasul 1: Funcția de transfer**

$$H(s) = \frac{25}{s^{2} + 4 s + 25}$$

**Pasul 2: $$Y(s) = H(s) \cdot U(s) = H(s) \cdot 1 = H(s)$$**

$$Y(s) = \frac{25}{s^{2} + 4 s + 25}$$

**Pasul 3: Expresia H(s) în domeniul Laplace**

$$H(s) = \frac{25}{s^{2} + 4 s + 25}$$

**Pasul 4: Factorizarea numitorului**

$$H(s) = \frac{25}{s^{2} + 4 s + 25}$$

**Pasul 5: Descompunerea în fracții parțiale**

$$H(s) = \frac{25}{s^{2} + 4 s + 25}$$

**Pasul 6: Transformata Laplace inversă**

$$h(t) = \mathcal{L}^{-1}\{\frac{25}{s^{2} + 4 s + 25}\}$$

$$h(t) = \frac{25 \sqrt{21} e^{- 2 t} \sin{\left(\sqrt{21} t \right)}}{21}$$

**Concluzie:** Funcția pondere: $$h(t) = \frac{25 \sqrt{21} e^{- 2 t} \sin{\left(\sqrt{21} t \right)}}{21}$$


### Eroarea Staționară — H2

> Eroarea staționară măsoară diferența dintre referință și ieșire la regim permanent. Se calculează folosind Teorema Valorii Finale: $$e_{st} = \lim_{s \to 0} \frac{s \cdot R(s)}{1 + H_{des}(s)}$$. Tipul sistemului (numărul de integratori) determină capacitatea de urmărire.

**Pasul 1: Identificarea tipului sistemului**

$$H(s) = \frac{25}{s^{2} + 4 s + 25}$$

Sistemul are **0 integrator(i)** (pol(i) în $$s=0$$) → **Sistem de tip 0**.

**Pasul 2: Calculul constantelor de eroare**

$$k_p = \lim_{s \to 0} H(s) = 1$$

$$k_v = \lim_{s \to 0} s \cdot H(s) = 0$$

$$k_a = \lim_{s \to 0} s^2 \cdot H(s) = 0$$

**Pasul 3: Eroarea staționară la treaptă unitară ($$R(s) = 1/s$$)**

$$e_{st,treapta} = \frac{1}{1 + k_p} = \frac{1}{1 + 1} = \frac{1}{2}$$

Eroarea la treaptă: $$e_{st} = \frac{1}{2}$$.

**Pasul 4: Eroarea staționară la rampă unitară ($$R(s) = 1/s^2$$)**

$$e_{st,rampa} = \frac{1}{k_v} = \frac{1}{0} = \infty$$

Eroarea la rampă: $$e_{st} = \infty$$.

**Pasul 5: Eroarea staționară la parabolă ($$R(s) = 1/s^3$$)**

$$e_{st,parabola} = \frac{1}{k_a} = \frac{1}{0} = \infty$$

**Pasul 6: Rezumat erori staționare**

| Intrare | Eroare |\n|---------|--------|\n| Treaptă | $$\frac{1}{2}$$ |\n| Rampă | $$\infty$$ |\n| Parabolă | $$\infty$$ |

**Concluzie:** Sistem de **tip 0**: eroare la treaptă = $$\frac{1}{2}$$, eroare la rampă = $$\infty$$, eroare la parabolă = $$\infty$$.


### Performanțe Temporale — H2

> Performanțele temporale caracterizează comportarea sistemului la intrare treaptă: suprareglajul ($$\sigma$$), timpul de vârf ($$t_{max}$$), timpul de stabilizare ($$t_s$$), timpul de creștere ($$t_r$$). Pentru sisteme de ordin II standard, aceste mărimi depind de factorul de amortizare $$\zeta$$ și pulsația naturală $$\omega_n$$.

**Pasul 1: Funcția de transfer**

$$H(s) = \frac{25}{s^{2} + 4 s + 25}$$

Sistem de ordin 2.

**Pasul 2: Comparare cu forma standard $$s^2 + 2\zeta\omega_n s + \omega_n^2$$**

$$\omega_n^2 = 25 \Rightarrow \omega_n = 5 \text{ rad/s}$$

$$2\zeta\omega_n = 4 \Rightarrow \zeta = \frac{2}{5}$$

$$k = 1$$

**Pasul 3: Clasificarea regimului**

$$\zeta = \frac{2}{5}$$

Regim: **subamortizat / oscilant amortizat (poli complex conjugați)**.

**Pasul 4: Performanțe temporale (sistem subamortizat)**

$$\omega_d = \omega_n\sqrt{1-\zeta^2} = \sqrt{21} \text{ rad/s}$$

$$\sigma = e^{-\pi\zeta/\sqrt{1-\zeta^2}} = e^{- \frac{2 \sqrt{21} \pi}{21}} \approx 25.38\%$$

$$t_{max} = \frac{\pi}{\omega_d} = \frac{\sqrt{21} \pi}{21} \text{ s}$$

$$t_s \approx \frac{4}{\zeta\omega_n} = 2 \text{ s}$$

**Concluzie:** Sistem de ordin II subamortizat: $$\zeta = \frac{2}{5}$$, $$\omega_n = 5$$ rad/s, suprareglaj $$\sigma = 25.38\%$$, $$t_s \approx 2$$ s.


### Analiza în Frecvență — H2

> Analiza în frecvență studiază comportarea sistemului la intrări sinusoidale. Diagrama Bode reprezintă modulul ($$|H(j\omega)|$$ în dB) și faza ($$\angle H(j\omega)$$) în funcție de pulsație. Marginile de stabilitate (câștig și fază) indică robustețea.

**Pasul 1: Funcția de transfer în frecvență $$H(j\omega)$$**

$$H(s) = \frac{25}{s^{2} + 4 s + 25}$$

$$H(j\omega) = \frac{25}{- \omega^{2} + 4 i \omega + 25}$$

**Pasul 2: Modulul și faza**

$$|H(j\omega)| = \frac{25}{\sqrt{\omega^{4} - 34 \omega^{2} + 625}}$$

$$\angle H(j\omega) = \arctan\frac{\text{Im}}{\text{Re}} = \operatorname{atan}_{2}{\left(- \frac{100 \omega}{\omega^{4} - 34 \omega^{2} + 625},\frac{25 \left(25 - \omega^{2}\right)}{\omega^{4} - 34 \omega^{2} + 625} \right)}$$

**Pasul 3: Câștiguri limită**

$$|H(j \cdot 0)| = 1$$

$$|H(j \cdot \infty)| = 0$$

Câștig la frecvență joasă: $$1$$ (trece-jos).

**Pasul 4: Marginile de stabilitate**

Marginea de câștig ($$G_m$$) și marginea de fază ($$P_m$$) se determină din diagramele Bode. Valorile exacte sunt calculate numeric și afișate pe grafic.

**Concluzie:** Analiza în frecvență completă. Câștig static: $$1$$. Consultați diagramele Bode și Nyquist pentru detalii.


### Locul Rădăcinilor — H2

> Locul rădăcinilor (Root Locus) arată traiectoria polilor sistemului în buclă închisă pe măsură ce câștigul $$k$$ variază de la $$0$$ la $$\infty$$. Regulile de trasare: ramurile pleacă din polii buclei deschise și ajung în zerouri (sau la infinit pe asimptote).

**Pasul 1: Polii și zerourile sistemului în buclă deschisă**

$$\text{Poli } (n=2): p_{1} = -2 - \sqrt{21} i, p_{2} = -2 + \sqrt{21} i$$

$$\text{Zerouri } (m=0): \text{nu are}$$

**Pasul 2: Numărul de ramuri**

$$\text{Număr ramuri} = n = 2$$

2 ramuri pleacă din poli; 0 ajung în zerouri, 2 merg la infinit.

**Pasul 3: Asimptotele locului rădăcinilor**

$$n - m = 2$$

$$\sigma_a = \frac{\sum Re(p_i) - \sum Re(z_i)}{n-m} = \frac{-4 - 0}{2} = -2$$

$$\theta_k = \frac{(2k+1) \cdot 180°}{2}: 90°, 270°$$

Centrul asimptotelor: $$\sigma_a = -2$$.

**Pasul 4: Punctele de desprindere (breakaway/break-in)**

$$\frac{d}{ds}\left(\frac{-P(s)}{Z(s)}\right) = 0$$

$$\text{Soluții: } -2$$

Puncte reale candidate: -2. Se verifică dacă aparțin segmentelor LR de pe axa reală.

**Pasul 5: Intersecția cu axa $$j\omega$$**

Se determină prin criteriul Routh-Hurwitz aplicat polinomului caracteristic al buclei închise, identificând valoarea lui $$k$$ pentru care un rând devine zero.

**Concluzie:** Locul rădăcinilor are 2 ramuri, pleacă din 2 poli și ajunge în 0 zerouri + 2 asimptote.


### Analiza în Spațiul Stărilor — H2

> Analiza în spațiul stărilor verifică proprietățile structurale ale sistemului: controlabilitatea (posibilitatea de a duce sistemul în orice stare prin intrare), observabilitatea (posibilitatea de a determina starea din ieșire) și minimalitatea (realizare de ordin minim, echivalentă cu controlabilitate + observabilitate simultane).

**Pasul 1: Matricele spațiului stărilor (Forma Canonică de Control)**

$$A = \left[\begin{matrix}0 & 1\\-25 & -4\end{matrix}\right]$$

$$B = \left[\begin{matrix}0\\1\end{matrix}\right]$$

$$C = \left[\begin{matrix}25 & 0\end{matrix}\right]$$

$$D = \left[\begin{matrix}0\end{matrix}\right]$$

Matricele au fost obținute prin conversia TF → FCC.

**Pasul 2: Verificarea controlabilității**

$$Q_c = [B \quad AB \quad \dots \quad A^{1}B] = \left[\begin{matrix}0 & 1\\1 & -4\end{matrix}\right]$$

$$\det(Q_c) = -1$$

$$\text{rang}(Q_c) = 2$$

rang($$Q_c$$) = 2 = 2 (ordinul sistemului). Sistemul **este controlabil**.

**Pasul 3: Verificarea observabilității**

$$Q_o = \begin{bmatrix} C \\ CA \\ \vdots \\ CA^{1} \end{bmatrix} = \left[\begin{matrix}25 & 0\\0 & 25\end{matrix}\right]$$

$$\det(Q_o) = 625$$

$$\text{rang}(Q_o) = 2$$

rang($$Q_o$$) = 2 = 2 (ordinul sistemului). Sistemul **este observabil**.

**Pasul 4: Verificarea minimalității**

Sistemul **este minimal** (controlabil: da, observabil: da).

**Pasul 5: Forma Canonică de Control (FCC)**

$$A_{FCC} = \left[\begin{matrix}0 & 1\\-25 & -4\end{matrix}\right]$$

$$B_{FCC} = \left[\begin{matrix}0\\1\end{matrix}\right]$$

$$C_{FCC} = \left[\begin{matrix}25 & 0\end{matrix}\right]$$

$$D_{FCC} = \left[\begin{matrix}0\end{matrix}\right]$$

**Pasul 6: Forma Canonică de Observare (FCO)**

$$A_{FCO} = A_{FCC}^T = \left[\begin{matrix}0 & -25\\1 & -4\end{matrix}\right]$$

$$B_{FCO} = C_{FCC}^T = \left[\begin{matrix}25\\0\end{matrix}\right]$$

$$C_{FCO} = B_{FCC}^T = \left[\begin{matrix}0 & 1\end{matrix}\right]$$

$$D_{FCO} = \left[\begin{matrix}0\end{matrix}\right]$$

**Concluzie:** Sistemul de ordin 2 este controlabil și observabil — realizare minimală.


---
## Sistemul `Hdes`

### Analiza Polilor și Zerourilor — Hdes

> Polii sunt valorile lui $s$ pentru care numitorul funcției de transfer se anulează. Zerourile sunt valorile lui $s$ pentru care numărătorul se anulează. Polii determină stabilitatea și caracterul răspunsului, iar zerourile influențează amplitudinea componentelor.

**Pasul 1: Funcția de transfer**

$$H(s) = \frac{2 - s}{s^{3} + 9 s^{2} + 23 s + 15}$$

**Pasul 2: Calculul polilor (rădăcinile numitorului)**

$$\text{Denominator: } s^{3} + 9 s^{2} + 23 s + 15 = 0$$

$$p_{1} = -5$$

$$p_{2} = -3$$

$$p_{3} = -1$$

$$p_{1} = -5$$ — real, stabil (semiplanul stâng)
$$p_{2} = -3$$ — real, stabil (semiplanul stâng)
$$p_{3} = -1$$ — real, stabil (semiplanul stâng)

**Pasul 3: Calculul zerourilor (rădăcinile numărătorului)**

$$\text{Numerator: } 2 - s = 0$$

$$z_{1} = 2$$

**Pasul 4: Clasificarea stabilității externe (BIBO)**

**Extern stabil** (BIBO stabil) — toți polii în semiplanul stâng.

**Pasul 5: Clasificarea regimului de funcționare**

Regim: **aperiodic amortizat**.

**Concluzie:** Sistemul are 3 pol(i) și 1 zero(uri). **Extern stabil** (BIBO stabil) — toți polii în semiplanul stâng. Regim: **aperiodic amortizat**.


### Analiza Stabilității — Hdes

> Criteriul Routh-Hurwitz determină numărul de poli cu parte reală pozitivă (instabili) fără a calcula explicit polii. Se construiește un tabel din coeficienții polinomului caracteristic, iar numărul de schimbări de semn pe prima coloană indică numărul de poli instabili.

**Pasul 1: Polinomul caracteristic**

$$P(s) = s^{3} + 9 s^{2} + 23 s + 15$$

Grad: 3. Coeficienți: ['1', '9', '23', '15'].

**Pasul 2: Verificarea condiției necesare**

Condiție necesară îndeplinită: toți coeficienții sunt prezenți și au același semn. Se continuă cu verificarea prin tabelul Routh.

**Pasul 3: Construcția tabelului Routh-Hurwitz**

$$\begin{array}{c|cc}
s^{3} & 1 & 23 \\
s^{2} & 9 & 15 \\
s^{1} & \frac{64}{3} & 0 \\
s^{0} & 15 & 0 \\
\end{array}$$

**Pasul 4: Interpretarea tabelului**

Nu există schimbări de semn pe prima coloană. **Sistemul este stabil.**

**Concluzie:** Sistemul este **stabil**.


### Răspunsul la Treaptă Unitară — Hdes

> Răspunsul la treaptă unitară se obține calculând $$Y(s) = H(s) \cdot \frac{1}{s}$$, urmat de descompunerea în fracții parțiale și aplicarea transformatei Laplace inverse. Valoarea finală se poate verifica prin Teorema Valorii Finale: $$y(\infty) = \lim_{s \to 0} s \cdot Y(s)$$.

**Pasul 1: Funcția de transfer**

$$H(s) = \frac{2 - s}{s^{3} + 9 s^{2} + 23 s + 15}$$

**Pasul 2: Calculul $$Y(s)$$ pentru intrare treaptă unitară $$U(s) = 1/s$$**

$$Y(s) = H(s) \cdot U(s) = \frac{2 - s}{s^{3} + 9 s^{2} + 23 s + 15} \cdot \frac{1}{s}$$

$$Y(s) = \frac{2 - s}{s^{4} + 9 s^{3} + 23 s^{2} + 15 s}$$

**Pasul 3: Expresia Y(s) în domeniul Laplace**

$$Y(s) = \frac{2 - s}{s^{4} + 9 s^{3} + 23 s^{2} + 15 s}$$

**Pasul 4: Factorizarea numitorului**

$$Y(s) = \frac{2 - s}{s \left(s + 1\right) \left(s + 3\right) \left(s + 5\right)}$$

**Pasul 5: Descompunerea în fracții parțiale**

$$Y(s) = - \frac{7}{40 \left(s + 5\right)} + \frac{5}{12 \left(s + 3\right)} - \frac{3}{8 \left(s + 1\right)} + \frac{2}{15 s}$$

**Pasul 6: Termenii descompunerii**

$$\text{Term: } - \frac{7}{40 \left(s + 5\right)}$$

$$\text{Term: } - \frac{3}{8 \left(s + 1\right)}$$

$$\text{Term: } \frac{2}{15 s}$$

$$\text{Term: } \frac{5}{12 \left(s + 3\right)}$$

**Pasul 7: Transformata Laplace inversă**

$$y(t) = \mathcal{L}^{-1}\{- \frac{7}{40 \left(s + 5\right)} + \frac{5}{12 \left(s + 3\right)} - \frac{3}{8 \left(s + 1\right)} + \frac{2}{15 s}\}$$

$$y(t) = \frac{2}{15} - \frac{3 e^{- t}}{8} + \frac{5 e^{- 3 t}}{12} - \frac{7 e^{- 5 t}}{40}$$

**Pasul 8: Verificare prin Teorema Valorii Finale**

$$y(\infty) = \lim_{s \to 0} s \cdot Y(s) = \lim_{s \to 0} \frac{2 - s}{s^{3} + 9 s^{2} + 23 s + 15} = \frac{2}{15}$$

Valoarea finală a răspunsului la treaptă: $$y(\infty) = \frac{2}{15}$$.

**Concluzie:** Răspunsul la treaptă: $$y(t) = \frac{2}{15} - \frac{3 e^{- t}}{8} + \frac{5 e^{- 3 t}}{12} - \frac{7 e^{- 5 t}}{40}$$


### Răspunsul la Impuls (Funcția Pondere) — Hdes

> Răspunsul la impuls (funcția pondere) este $$h(t) = \mathcal{L}^{-1}\{H(s)\}$$. Reprezintă răspunsul sistemului la intrarea $$u(t) = \delta(t)$$, adică $$U(s) = 1$$.

**Pasul 1: Funcția de transfer**

$$H(s) = \frac{2 - s}{s^{3} + 9 s^{2} + 23 s + 15}$$

**Pasul 2: $$Y(s) = H(s) \cdot U(s) = H(s) \cdot 1 = H(s)$$**

$$Y(s) = \frac{2 - s}{s^{3} + 9 s^{2} + 23 s + 15}$$

**Pasul 3: Expresia H(s) în domeniul Laplace**

$$H(s) = \frac{2 - s}{s^{3} + 9 s^{2} + 23 s + 15}$$

**Pasul 4: Factorizarea numitorului**

$$H(s) = \frac{2 - s}{\left(s + 1\right) \left(s + 3\right) \left(s + 5\right)}$$

**Pasul 5: Descompunerea în fracții parțiale**

$$H(s) = \frac{7}{8 \left(s + 5\right)} - \frac{5}{4 \left(s + 3\right)} + \frac{3}{8 \left(s + 1\right)}$$

**Pasul 6: Termenii descompunerii**

$$\text{Term: } - \frac{5}{4 \left(s + 3\right)}$$

$$\text{Term: } \frac{3}{8 \left(s + 1\right)}$$

$$\text{Term: } \frac{7}{8 \left(s + 5\right)}$$

**Pasul 7: Transformata Laplace inversă**

$$h(t) = \mathcal{L}^{-1}\{\frac{7}{8 \left(s + 5\right)} - \frac{5}{4 \left(s + 3\right)} + \frac{3}{8 \left(s + 1\right)}\}$$

$$h(t) = \frac{\left(3 e^{4 t} - 10 e^{2 t} + 7\right) e^{- 5 t}}{8}$$

**Concluzie:** Funcția pondere: $$h(t) = \frac{\left(3 e^{4 t} - 10 e^{2 t} + 7\right) e^{- 5 t}}{8}$$


### Eroarea Staționară — Hdes

> Eroarea staționară măsoară diferența dintre referință și ieșire la regim permanent. Se calculează folosind Teorema Valorii Finale: $$e_{st} = \lim_{s \to 0} \frac{s \cdot R(s)}{1 + H_{des}(s)}$$. Tipul sistemului (numărul de integratori) determină capacitatea de urmărire.

**Pasul 1: Identificarea tipului sistemului**

$$H(s) = \frac{2 - s}{s^{3} + 9 s^{2} + 23 s + 15}$$

Sistemul are **0 integrator(i)** (pol(i) în $$s=0$$) → **Sistem de tip 0**.

**Pasul 2: Calculul constantelor de eroare**

$$k_p = \lim_{s \to 0} H(s) = \frac{2}{15}$$

$$k_v = \lim_{s \to 0} s \cdot H(s) = 0$$

$$k_a = \lim_{s \to 0} s^2 \cdot H(s) = 0$$

**Pasul 3: Eroarea staționară la treaptă unitară ($$R(s) = 1/s$$)**

$$e_{st,treapta} = \frac{1}{1 + k_p} = \frac{1}{1 + \frac{2}{15}} = \frac{15}{17}$$

Eroarea la treaptă: $$e_{st} = \frac{15}{17}$$.

**Pasul 4: Eroarea staționară la rampă unitară ($$R(s) = 1/s^2$$)**

$$e_{st,rampa} = \frac{1}{k_v} = \frac{1}{0} = \infty$$

Eroarea la rampă: $$e_{st} = \infty$$.

**Pasul 5: Eroarea staționară la parabolă ($$R(s) = 1/s^3$$)**

$$e_{st,parabola} = \frac{1}{k_a} = \frac{1}{0} = \infty$$

**Pasul 6: Rezumat erori staționare**

| Intrare | Eroare |\n|---------|--------|\n| Treaptă | $$\frac{15}{17}$$ |\n| Rampă | $$\infty$$ |\n| Parabolă | $$\infty$$ |

**Concluzie:** Sistem de **tip 0**: eroare la treaptă = $$\frac{15}{17}$$, eroare la rampă = $$\infty$$, eroare la parabolă = $$\infty$$.


### Performanțe Temporale — Hdes

> Performanțele temporale caracterizează comportarea sistemului la intrare treaptă: suprareglajul ($$\sigma$$), timpul de vârf ($$t_{max}$$), timpul de stabilizare ($$t_s$$), timpul de creștere ($$t_r$$). Pentru sisteme de ordin II standard, aceste mărimi depind de factorul de amortizare $$\zeta$$ și pulsația naturală $$\omega_n$$.

**Pasul 1: Funcția de transfer**

$$H(s) = \frac{2 - s}{s^{3} + 9 s^{2} + 23 s + 15}$$

Sistem de ordin 3.

**Pasul 2: Polul dominant**

$$p_{dom} = -1$$

Polul dominant determină aproximativ comportarea tranzitorie. Timp de stabilizare estimat: $t_s \approx 4/|\text{Re}(p_{dom})| = 4$ s.

**Concluzie:** Sistem de ordin 3. Polul dominant: $$-1$$. Timp de stabilizare estimat: $$\approx 4$$ s.


### Analiza în Frecvență — Hdes

> Analiza în frecvență studiază comportarea sistemului la intrări sinusoidale. Diagrama Bode reprezintă modulul ($$|H(j\omega)|$$ în dB) și faza ($$\angle H(j\omega)$$) în funcție de pulsație. Marginile de stabilitate (câștig și fază) indică robustețea.

**Pasul 1: Funcția de transfer în frecvență $$H(j\omega)$$**

$$H(s) = \frac{2 - s}{s^{3} + 9 s^{2} + 23 s + 15}$$

$$H(j\omega) = \frac{i \omega - 2}{i \omega^{3} + 9 \omega^{2} - 23 i \omega - 15}$$

**Pasul 2: Modulul și faza**

$$|H(j\omega)| = \frac{\sqrt{\omega^{8} + 39 \omega^{6} + 399 \omega^{4} + 1261 \omega^{2} + 900}}{\omega^{6} + 35 \omega^{4} + 259 \omega^{2} + 225}$$

$$\angle H(j\omega) = \arctan\frac{\text{Im}}{\text{Re}} = \operatorname{atan}_{2}{\left(\frac{\omega \left(11 \omega^{2} - 61\right)}{\omega^{6} + 35 \omega^{4} + 259 \omega^{2} + 225},\frac{\omega^{4} - 41 \omega^{2} + 30}{\omega^{6} + 35 \omega^{4} + 259 \omega^{2} + 225} \right)}$$

**Pasul 3: Câștiguri limită**

$$|H(j \cdot 0)| = \frac{2}{15}$$

$$|H(j \cdot \infty)| = 0$$

Câștig la frecvență joasă: $$\frac{2}{15}$$ (trece-jos).

**Pasul 4: Frecvențele de frângere**

$$\omega_{p,1} = |-5| = 5 \text{ rad/s (pol)}$$

$$\omega_{p,2} = |-3| = 3 \text{ rad/s (pol)}$$

$$\omega_{p,3} = |-1| = 1 \text{ rad/s (pol)}$$

$$\omega_{z,1} = |2| = 2 \text{ rad/s (zero)}$$

La fiecare frecvență de frângere, panta diagramei Bode se modifică cu ±20 dB/dec.

**Pasul 5: Marginile de stabilitate**

Marginea de câștig ($$G_m$$) și marginea de fază ($$P_m$$) se determină din diagramele Bode. Valorile exacte sunt calculate numeric și afișate pe grafic.

**Concluzie:** Analiza în frecvență completă. Câștig static: $$\frac{2}{15}$$. Consultați diagramele Bode și Nyquist pentru detalii.


### Locul Rădăcinilor — Hdes

> Locul rădăcinilor (Root Locus) arată traiectoria polilor sistemului în buclă închisă pe măsură ce câștigul $$k$$ variază de la $$0$$ la $$\infty$$. Regulile de trasare: ramurile pleacă din polii buclei deschise și ajung în zerouri (sau la infinit pe asimptote).

**Pasul 1: Polii și zerourile sistemului în buclă deschisă**

$$\text{Poli } (n=3): p_{1} = -5, p_{2} = -3, p_{3} = -1$$

$$\text{Zerouri } (m=1): z_{1} = 2$$

**Pasul 2: Numărul de ramuri**

$$\text{Număr ramuri} = n = 3$$

3 ramuri pleacă din poli; 1 ajung în zerouri, 2 merg la infinit.

**Pasul 3: Asimptotele locului rădăcinilor**

$$n - m = 2$$

$$\sigma_a = \frac{\sum Re(p_i) - \sum Re(z_i)}{n-m} = \frac{-9 - 2}{2} = - \frac{11}{2}$$

$$\theta_k = \frac{(2k+1) \cdot 180°}{2}: 90°, 270°$$

Centrul asimptotelor: $$\sigma_a = - \frac{11}{2}$$.

**Pasul 4: Segmente pe axa reală**

$$\text{Singularități reale: } 2, -1, -3, -5$$

Un punct pe axa reală aparține LR dacă la dreapta sa se află un număr impar de poli și zerouri reale.

**Pasul 5: Punctele de desprindere (breakaway/break-in)**

$$\frac{d}{ds}\left(\frac{-P(s)}{Z(s)}\right) = 0$$

$$\text{Soluții: } - \frac{1}{2} + \left(- \frac{1}{2} - \frac{\sqrt{3} i}{2}\right) \sqrt[3]{\frac{85}{8} + \frac{5 \sqrt{21} i}{2}} + \frac{25}{4 \left(- \frac{1}{2} - \frac{\sqrt{3} i}{2}\right) \sqrt[3]{\frac{85}{8} + \frac{5 \sqrt{21} i}{2}}}, - \frac{1}{2} + \frac{25}{4 \left(- \frac{1}{2} + \frac{\sqrt{3} i}{2}\right) \sqrt[3]{\frac{85}{8} + \frac{5 \sqrt{21} i}{2}}} + \left(- \frac{1}{2} + \frac{\sqrt{3} i}{2}\right) \sqrt[3]{\frac{85}{8} + \frac{5 \sqrt{21} i}{2}}, - \frac{1}{2} + \frac{25}{4 \sqrt[3]{\frac{85}{8} + \frac{5 \sqrt{21} i}{2}}} + \sqrt[3]{\frac{85}{8} + \frac{5 \sqrt{21} i}{2}}$$

Puncte reale candidate: - \frac{1}{2} + \frac{25}{4 \sqrt[3]{\frac{85}{8} + \frac{5 \sqrt{21} i}{2}}} + \sqrt[3]{\frac{85}{8} + \frac{5 \sqrt{21} i}{2}}. Se verifică dacă aparțin segmentelor LR de pe axa reală.

**Pasul 6: Intersecția cu axa $$j\omega$$**

Se determină prin criteriul Routh-Hurwitz aplicat polinomului caracteristic al buclei închise, identificând valoarea lui $$k$$ pentru care un rând devine zero.

**Concluzie:** Locul rădăcinilor are 3 ramuri, pleacă din 3 poli și ajunge în 1 zerouri + 2 asimptote.


### Analiza în Spațiul Stărilor — Hdes

> Analiza în spațiul stărilor verifică proprietățile structurale ale sistemului: controlabilitatea (posibilitatea de a duce sistemul în orice stare prin intrare), observabilitatea (posibilitatea de a determina starea din ieșire) și minimalitatea (realizare de ordin minim, echivalentă cu controlabilitate + observabilitate simultane).

**Pasul 1: Matricele spațiului stărilor (Forma Canonică de Control)**

$$A = \left[\begin{matrix}0 & 1 & 0\\0 & 0 & 1\\-15 & -23 & -9\end{matrix}\right]$$

$$B = \left[\begin{matrix}0\\0\\1\end{matrix}\right]$$

$$C = \left[\begin{matrix}2 & -1 & 0\end{matrix}\right]$$

$$D = \left[\begin{matrix}0\end{matrix}\right]$$

Matricele au fost obținute prin conversia TF → FCC.

**Pasul 2: Verificarea controlabilității**

$$Q_c = [B \quad AB \quad \dots \quad A^{2}B] = \left[\begin{matrix}0 & 0 & 1\\0 & 1 & -9\\1 & -9 & 58\end{matrix}\right]$$

$$\det(Q_c) = -1$$

$$\text{rang}(Q_c) = 3$$

rang($$Q_c$$) = 3 = 3 (ordinul sistemului). Sistemul **este controlabil**.

**Pasul 3: Verificarea observabilității**

$$Q_o = \begin{bmatrix} C \\ CA \\ \vdots \\ CA^{2} \end{bmatrix} = \left[\begin{matrix}2 & -1 & 0\\0 & 2 & -1\\15 & 23 & 11\end{matrix}\right]$$

$$\det(Q_o) = 105$$

$$\text{rang}(Q_o) = 3$$

rang($$Q_o$$) = 3 = 3 (ordinul sistemului). Sistemul **este observabil**.

**Pasul 4: Verificarea minimalității**

Sistemul **este minimal** (controlabil: da, observabil: da).

**Pasul 5: Forma Canonică de Control (FCC)**

$$A_{FCC} = \left[\begin{matrix}0 & 1 & 0\\0 & 0 & 1\\-15 & -23 & -9\end{matrix}\right]$$

$$B_{FCC} = \left[\begin{matrix}0\\0\\1\end{matrix}\right]$$

$$C_{FCC} = \left[\begin{matrix}2 & -1 & 0\end{matrix}\right]$$

$$D_{FCC} = \left[\begin{matrix}0\end{matrix}\right]$$

**Pasul 6: Forma Canonică de Observare (FCO)**

$$A_{FCO} = A_{FCC}^T = \left[\begin{matrix}0 & 0 & -15\\1 & 0 & -23\\0 & 1 & -9\end{matrix}\right]$$

$$B_{FCO} = C_{FCC}^T = \left[\begin{matrix}2\\-1\\0\end{matrix}\right]$$

$$C_{FCO} = B_{FCC}^T = \left[\begin{matrix}0 & 0 & 1\end{matrix}\right]$$

$$D_{FCO} = \left[\begin{matrix}0\end{matrix}\right]$$

**Concluzie:** Sistemul de ordin 3 este controlabil și observabil — realizare minimală.


---
## Sistemul `H4`

### Analiza Polilor și Zerourilor — H4

> Polii sunt valorile lui $s$ pentru care numitorul funcției de transfer se anulează. Zerourile sunt valorile lui $s$ pentru care numărătorul se anulează. Polii determină stabilitatea și caracterul răspunsului, iar zerourile influențează amplitudinea componentelor.

**Pasul 1: Funcția de transfer**

$$H(s) = \frac{1}{s^{3} + 6 s^{2} + 11 s + 6}$$

**Pasul 2: Calculul polilor (rădăcinile numitorului)**

$$\text{Denominator: } s^{3} + 6 s^{2} + 11 s + 6 = 0$$

$$p_{1} = -3$$

$$p_{2} = -2$$

$$p_{3} = -1$$

$$p_{1} = -3$$ — real, stabil (semiplanul stâng)
$$p_{2} = -2$$ — real, stabil (semiplanul stâng)
$$p_{3} = -1$$ — real, stabil (semiplanul stâng)

**Pasul 3: Calculul zerourilor**

Sistemul nu are zerouri finite.

**Pasul 4: Clasificarea stabilității externe (BIBO)**

**Extern stabil** (BIBO stabil) — toți polii în semiplanul stâng.

**Pasul 5: Clasificarea regimului de funcționare**

Regim: **aperiodic amortizat**.

**Concluzie:** Sistemul are 3 pol(i) și 0 zero(uri). **Extern stabil** (BIBO stabil) — toți polii în semiplanul stâng. Regim: **aperiodic amortizat**.


### Analiza Stabilității — H4

> Criteriul Routh-Hurwitz determină numărul de poli cu parte reală pozitivă (instabili) fără a calcula explicit polii. Se construiește un tabel din coeficienții polinomului caracteristic, iar numărul de schimbări de semn pe prima coloană indică numărul de poli instabili.

**Pasul 1: Polinomul caracteristic**

$$P(s) = s^{3} + 6 s^{2} + 11 s + 6$$

Grad: 3. Coeficienți: ['1', '6', '11', '6'].

**Pasul 2: Verificarea condiției necesare**

Condiție necesară îndeplinită: toți coeficienții sunt prezenți și au același semn. Se continuă cu verificarea prin tabelul Routh.

**Pasul 3: Construcția tabelului Routh-Hurwitz**

$$\begin{array}{c|cc}
s^{3} & 1 & 11 \\
s^{2} & 6 & 6 \\
s^{1} & 10 & 0 \\
s^{0} & 6 & 0 \\
\end{array}$$

**Pasul 4: Interpretarea tabelului**

Nu există schimbări de semn pe prima coloană. **Sistemul este stabil.**

**Concluzie:** Sistemul este **stabil**.


### Răspunsul la Treaptă Unitară — H4

> Răspunsul la treaptă unitară se obține calculând $$Y(s) = H(s) \cdot \frac{1}{s}$$, urmat de descompunerea în fracții parțiale și aplicarea transformatei Laplace inverse. Valoarea finală se poate verifica prin Teorema Valorii Finale: $$y(\infty) = \lim_{s \to 0} s \cdot Y(s)$$.

**Pasul 1: Funcția de transfer**

$$H(s) = \frac{1}{s^{3} + 6 s^{2} + 11 s + 6}$$

**Pasul 2: Calculul $$Y(s)$$ pentru intrare treaptă unitară $$U(s) = 1/s$$**

$$Y(s) = H(s) \cdot U(s) = \frac{1}{s^{3} + 6 s^{2} + 11 s + 6} \cdot \frac{1}{s}$$

$$Y(s) = \frac{1}{s^{4} + 6 s^{3} + 11 s^{2} + 6 s}$$

**Pasul 3: Expresia Y(s) în domeniul Laplace**

$$Y(s) = \frac{1}{s^{4} + 6 s^{3} + 11 s^{2} + 6 s}$$

**Pasul 4: Factorizarea numitorului**

$$Y(s) = \frac{1}{s \left(s + 1\right) \left(s + 2\right) \left(s + 3\right)}$$

**Pasul 5: Descompunerea în fracții parțiale**

$$Y(s) = - \frac{1}{6 \left(s + 3\right)} + \frac{1}{2 \left(s + 2\right)} - \frac{1}{2 \left(s + 1\right)} + \frac{1}{6 s}$$

**Pasul 6: Termenii descompunerii**

$$\text{Term: } \frac{1}{2 \left(s + 2\right)}$$

$$\text{Term: } - \frac{1}{2 \left(s + 1\right)}$$

$$\text{Term: } - \frac{1}{6 \left(s + 3\right)}$$

$$\text{Term: } \frac{1}{6 s}$$

**Pasul 7: Transformata Laplace inversă**

$$y(t) = \mathcal{L}^{-1}\{- \frac{1}{6 \left(s + 3\right)} + \frac{1}{2 \left(s + 2\right)} - \frac{1}{2 \left(s + 1\right)} + \frac{1}{6 s}\}$$

$$y(t) = \frac{\left(e^{3 t} - 3 e^{2 t} + 3 e^{t} - 1\right) e^{- 3 t}}{6}$$

**Pasul 8: Verificare prin Teorema Valorii Finale**

$$y(\infty) = \lim_{s \to 0} s \cdot Y(s) = \lim_{s \to 0} \frac{1}{s^{3} + 6 s^{2} + 11 s + 6} = \frac{1}{6}$$

Valoarea finală a răspunsului la treaptă: $$y(\infty) = \frac{1}{6}$$.

**Concluzie:** Răspunsul la treaptă: $$y(t) = \frac{\left(e^{3 t} - 3 e^{2 t} + 3 e^{t} - 1\right) e^{- 3 t}}{6}$$


### Răspunsul la Impuls (Funcția Pondere) — H4

> Răspunsul la impuls (funcția pondere) este $$h(t) = \mathcal{L}^{-1}\{H(s)\}$$. Reprezintă răspunsul sistemului la intrarea $$u(t) = \delta(t)$$, adică $$U(s) = 1$$.

**Pasul 1: Funcția de transfer**

$$H(s) = \frac{1}{s^{3} + 6 s^{2} + 11 s + 6}$$

**Pasul 2: $$Y(s) = H(s) \cdot U(s) = H(s) \cdot 1 = H(s)$$**

$$Y(s) = \frac{1}{s^{3} + 6 s^{2} + 11 s + 6}$$

**Pasul 3: Expresia H(s) în domeniul Laplace**

$$H(s) = \frac{1}{s^{3} + 6 s^{2} + 11 s + 6}$$

**Pasul 4: Factorizarea numitorului**

$$H(s) = \frac{1}{\left(s + 1\right) \left(s + 2\right) \left(s + 3\right)}$$

**Pasul 5: Descompunerea în fracții parțiale**

$$H(s) = \frac{1}{2 \left(s + 3\right)} - \frac{1}{s + 2} + \frac{1}{2 \left(s + 1\right)}$$

**Pasul 6: Termenii descompunerii**

$$\text{Term: } \frac{1}{2 \left(s + 1\right)}$$

$$\text{Term: } \frac{1}{2 \left(s + 3\right)}$$

$$\text{Term: } - \frac{1}{s + 2}$$

**Pasul 7: Transformata Laplace inversă**

$$h(t) = \mathcal{L}^{-1}\{\frac{1}{2 \left(s + 3\right)} - \frac{1}{s + 2} + \frac{1}{2 \left(s + 1\right)}\}$$

$$h(t) = \frac{\left(e^{2 t} - 2 e^{t} + 1\right) e^{- 3 t}}{2}$$

**Concluzie:** Funcția pondere: $$h(t) = \frac{\left(e^{2 t} - 2 e^{t} + 1\right) e^{- 3 t}}{2}$$


### Eroarea Staționară — H4

> Eroarea staționară măsoară diferența dintre referință și ieșire la regim permanent. Se calculează folosind Teorema Valorii Finale: $$e_{st} = \lim_{s \to 0} \frac{s \cdot R(s)}{1 + H_{des}(s)}$$. Tipul sistemului (numărul de integratori) determină capacitatea de urmărire.

**Pasul 1: Identificarea tipului sistemului**

$$H(s) = \frac{1}{s^{3} + 6 s^{2} + 11 s + 6}$$

Sistemul are **0 integrator(i)** (pol(i) în $$s=0$$) → **Sistem de tip 0**.

**Pasul 2: Calculul constantelor de eroare**

$$k_p = \lim_{s \to 0} H(s) = \frac{1}{6}$$

$$k_v = \lim_{s \to 0} s \cdot H(s) = 0$$

$$k_a = \lim_{s \to 0} s^2 \cdot H(s) = 0$$

**Pasul 3: Eroarea staționară la treaptă unitară ($$R(s) = 1/s$$)**

$$e_{st,treapta} = \frac{1}{1 + k_p} = \frac{1}{1 + \frac{1}{6}} = \frac{6}{7}$$

Eroarea la treaptă: $$e_{st} = \frac{6}{7}$$.

**Pasul 4: Eroarea staționară la rampă unitară ($$R(s) = 1/s^2$$)**

$$e_{st,rampa} = \frac{1}{k_v} = \frac{1}{0} = \infty$$

Eroarea la rampă: $$e_{st} = \infty$$.

**Pasul 5: Eroarea staționară la parabolă ($$R(s) = 1/s^3$$)**

$$e_{st,parabola} = \frac{1}{k_a} = \frac{1}{0} = \infty$$

**Pasul 6: Rezumat erori staționare**

| Intrare | Eroare |\n|---------|--------|\n| Treaptă | $$\frac{6}{7}$$ |\n| Rampă | $$\infty$$ |\n| Parabolă | $$\infty$$ |

**Concluzie:** Sistem de **tip 0**: eroare la treaptă = $$\frac{6}{7}$$, eroare la rampă = $$\infty$$, eroare la parabolă = $$\infty$$.


### Performanțe Temporale — H4

> Performanțele temporale caracterizează comportarea sistemului la intrare treaptă: suprareglajul ($$\sigma$$), timpul de vârf ($$t_{max}$$), timpul de stabilizare ($$t_s$$), timpul de creștere ($$t_r$$). Pentru sisteme de ordin II standard, aceste mărimi depind de factorul de amortizare $$\zeta$$ și pulsația naturală $$\omega_n$$.

**Pasul 1: Funcția de transfer**

$$H(s) = \frac{1}{s^{3} + 6 s^{2} + 11 s + 6}$$

Sistem de ordin 3.

**Pasul 2: Polul dominant**

$$p_{dom} = -1$$

Polul dominant determină aproximativ comportarea tranzitorie. Timp de stabilizare estimat: $t_s \approx 4/|\text{Re}(p_{dom})| = 4$ s.

**Concluzie:** Sistem de ordin 3. Polul dominant: $$-1$$. Timp de stabilizare estimat: $$\approx 4$$ s.


### Analiza în Frecvență — H4

> Analiza în frecvență studiază comportarea sistemului la intrări sinusoidale. Diagrama Bode reprezintă modulul ($$|H(j\omega)|$$ în dB) și faza ($$\angle H(j\omega)$$) în funcție de pulsație. Marginile de stabilitate (câștig și fază) indică robustețea.

**Pasul 1: Funcția de transfer în frecvență $$H(j\omega)$$**

$$H(s) = \frac{1}{s^{3} + 6 s^{2} + 11 s + 6}$$

$$H(j\omega) = \frac{i}{\omega^{3} - 6 i \omega^{2} - 11 \omega + 6 i}$$

**Pasul 2: Modulul și faza**

$$|H(j\omega)| = \frac{1}{\sqrt{\omega^{6} + 14 \omega^{4} + 49 \omega^{2} + 36}}$$

$$\angle H(j\omega) = \arctan\frac{\text{Im}}{\text{Re}} = \operatorname{atan}_{2}{\left(\frac{\omega \left(\omega^{2} - 11\right)}{\omega^{6} + 14 \omega^{4} + 49 \omega^{2} + 36},\frac{6 \left(1 - \omega^{2}\right)}{\omega^{6} + 14 \omega^{4} + 49 \omega^{2} + 36} \right)}$$

**Pasul 3: Câștiguri limită**

$$|H(j \cdot 0)| = \frac{1}{6}$$

$$|H(j \cdot \infty)| = 0$$

Câștig la frecvență joasă: $$\frac{1}{6}$$ (trece-jos).

**Pasul 4: Frecvențele de frângere**

$$\omega_{p,1} = |-3| = 3 \text{ rad/s (pol)}$$

$$\omega_{p,2} = |-2| = 2 \text{ rad/s (pol)}$$

$$\omega_{p,3} = |-1| = 1 \text{ rad/s (pol)}$$

La fiecare frecvență de frângere, panta diagramei Bode se modifică cu ±20 dB/dec.

**Pasul 5: Marginile de stabilitate**

Marginea de câștig ($$G_m$$) și marginea de fază ($$P_m$$) se determină din diagramele Bode. Valorile exacte sunt calculate numeric și afișate pe grafic.

**Concluzie:** Analiza în frecvență completă. Câștig static: $$\frac{1}{6}$$. Consultați diagramele Bode și Nyquist pentru detalii.


### Locul Rădăcinilor — H4

> Locul rădăcinilor (Root Locus) arată traiectoria polilor sistemului în buclă închisă pe măsură ce câștigul $$k$$ variază de la $$0$$ la $$\infty$$. Regulile de trasare: ramurile pleacă din polii buclei deschise și ajung în zerouri (sau la infinit pe asimptote).

**Pasul 1: Polii și zerourile sistemului în buclă deschisă**

$$\text{Poli } (n=3): p_{1} = -3, p_{2} = -2, p_{3} = -1$$

$$\text{Zerouri } (m=0): \text{nu are}$$

**Pasul 2: Numărul de ramuri**

$$\text{Număr ramuri} = n = 3$$

3 ramuri pleacă din poli; 0 ajung în zerouri, 3 merg la infinit.

**Pasul 3: Asimptotele locului rădăcinilor**

$$n - m = 3$$

$$\sigma_a = \frac{\sum Re(p_i) - \sum Re(z_i)}{n-m} = \frac{-6 - 0}{3} = -2$$

$$\theta_k = \frac{(2k+1) \cdot 180°}{3}: 60°, 180°, 300°$$

Centrul asimptotelor: $$\sigma_a = -2$$.

**Pasul 4: Segmente pe axa reală**

$$\text{Singularități reale: } -1, -2, -3$$

Un punct pe axa reală aparține LR dacă la dreapta sa se află un număr impar de poli și zerouri reale.

**Pasul 5: Punctele de desprindere (breakaway/break-in)**

$$\frac{d}{ds}\left(\frac{-P(s)}{Z(s)}\right) = 0$$

$$\text{Soluții: } -2 - \frac{\sqrt{3}}{3}, -2 + \frac{\sqrt{3}}{3}$$

Puncte reale candidate: -2 - \frac{\sqrt{3}}{3}, -2 + \frac{\sqrt{3}}{3}. Se verifică dacă aparțin segmentelor LR de pe axa reală.

**Pasul 6: Intersecția cu axa $$j\omega$$**

Se determină prin criteriul Routh-Hurwitz aplicat polinomului caracteristic al buclei închise, identificând valoarea lui $$k$$ pentru care un rând devine zero.

**Concluzie:** Locul rădăcinilor are 3 ramuri, pleacă din 3 poli și ajunge în 0 zerouri + 3 asimptote.


### Analiza în Spațiul Stărilor — H4

> Analiza în spațiul stărilor verifică proprietățile structurale ale sistemului: controlabilitatea (posibilitatea de a duce sistemul în orice stare prin intrare), observabilitatea (posibilitatea de a determina starea din ieșire) și minimalitatea (realizare de ordin minim, echivalentă cu controlabilitate + observabilitate simultane).

**Pasul 1: Matricele spațiului stărilor (Forma Canonică de Control)**

$$A = \left[\begin{matrix}0 & 1 & 0\\0 & 0 & 1\\-6 & -11 & -6\end{matrix}\right]$$

$$B = \left[\begin{matrix}0\\0\\1\end{matrix}\right]$$

$$C = \left[\begin{matrix}1 & 0 & 0\end{matrix}\right]$$

$$D = \left[\begin{matrix}0\end{matrix}\right]$$

Matricele au fost obținute prin conversia TF → FCC.

**Pasul 2: Verificarea controlabilității**

$$Q_c = [B \quad AB \quad \dots \quad A^{2}B] = \left[\begin{matrix}0 & 0 & 1\\0 & 1 & -6\\1 & -6 & 25\end{matrix}\right]$$

$$\det(Q_c) = -1$$

$$\text{rang}(Q_c) = 3$$

rang($$Q_c$$) = 3 = 3 (ordinul sistemului). Sistemul **este controlabil**.

**Pasul 3: Verificarea observabilității**

$$Q_o = \begin{bmatrix} C \\ CA \\ \vdots \\ CA^{2} \end{bmatrix} = \left[\begin{matrix}1 & 0 & 0\\0 & 1 & 0\\0 & 0 & 1\end{matrix}\right]$$

$$\det(Q_o) = 1$$

$$\text{rang}(Q_o) = 3$$

rang($$Q_o$$) = 3 = 3 (ordinul sistemului). Sistemul **este observabil**.

**Pasul 4: Verificarea minimalității**

Sistemul **este minimal** (controlabil: da, observabil: da).

**Pasul 5: Forma Canonică de Control (FCC)**

$$A_{FCC} = \left[\begin{matrix}0 & 1 & 0\\0 & 0 & 1\\-6 & -11 & -6\end{matrix}\right]$$

$$B_{FCC} = \left[\begin{matrix}0\\0\\1\end{matrix}\right]$$

$$C_{FCC} = \left[\begin{matrix}1 & 0 & 0\end{matrix}\right]$$

$$D_{FCC} = \left[\begin{matrix}0\end{matrix}\right]$$

**Pasul 6: Forma Canonică de Observare (FCO)**

$$A_{FCO} = A_{FCC}^T = \left[\begin{matrix}0 & 0 & -6\\1 & 0 & -11\\0 & 1 & -6\end{matrix}\right]$$

$$B_{FCO} = C_{FCC}^T = \left[\begin{matrix}1\\0\\0\end{matrix}\right]$$

$$C_{FCO} = B_{FCC}^T = \left[\begin{matrix}0 & 0 & 1\end{matrix}\right]$$

$$D_{FCO} = \left[\begin{matrix}0\end{matrix}\right]$$

**Concluzie:** Sistemul de ordin 3 este controlabil și observabil — realizare minimală.


---
## Sistemul `sys_ss`

### Analiza Polilor și Zerourilor — sys_ss

> Polii sunt valorile lui $s$ pentru care numitorul funcției de transfer se anulează. Zerourile sunt valorile lui $s$ pentru care numărătorul se anulează. Polii determină stabilitatea și caracterul răspunsului, iar zerourile influențează amplitudinea componentelor.

**Pasul 1: Funcția de transfer**

$$H(s) = \frac{1.0}{1.0 s^{2} + 3.0 s + 2.0}$$

**Pasul 2: Calculul polilor (rădăcinile numitorului)**

$$\text{Denominator: } 1.0 s^{2} + 3.0 s + 2.0 = 0$$

$$p_{1} = -2.0$$

$$p_{2} = -1.0$$

$$p_{1} = -2.0$$ — real, stabil (semiplanul stâng)
$$p_{2} = -1.0$$ — real, stabil (semiplanul stâng)

**Pasul 3: Calculul zerourilor**

Sistemul nu are zerouri finite.

**Pasul 4: Clasificarea stabilității externe (BIBO)**

**Extern stabil** (BIBO stabil) — toți polii în semiplanul stâng.

**Pasul 5: Clasificarea regimului de funcționare**

Regim: **aperiodic amortizat**.

**Concluzie:** Sistemul are 2 pol(i) și 0 zero(uri). **Extern stabil** (BIBO stabil) — toți polii în semiplanul stâng. Regim: **aperiodic amortizat**.


### Analiza Stabilității — sys_ss

> Criteriul Routh-Hurwitz determină numărul de poli cu parte reală pozitivă (instabili) fără a calcula explicit polii. Se construiește un tabel din coeficienții polinomului caracteristic, iar numărul de schimbări de semn pe prima coloană indică numărul de poli instabili.

**Pasul 1: Polinomul caracteristic**

$$P(s) = 1.0 s^{2} + 3.0 s + 2.0$$

Grad: 2. Coeficienți: ['1.00000000000000', '3.00000000000000', '2.00000000000000'].

**Pasul 2: Verificarea condiției necesare**

Condiție necesară îndeplinită: toți coeficienții sunt prezenți și au același semn. Se continuă cu verificarea prin tabelul Routh.

**Pasul 3: Construcția tabelului Routh-Hurwitz**

$$\begin{array}{c|cc}
s^{2} & 1.0 & 2.0 \\
s^{1} & 3.0 & 0 \\
s^{0} & 2.0 & 0 \\
\end{array}$$

**Pasul 4: Interpretarea tabelului**

Nu există schimbări de semn pe prima coloană. **Sistemul este stabil.**

**Concluzie:** Sistemul este **stabil**.


### Răspunsul la Treaptă Unitară — sys_ss

> Răspunsul la treaptă unitară se obține calculând $$Y(s) = H(s) \cdot \frac{1}{s}$$, urmat de descompunerea în fracții parțiale și aplicarea transformatei Laplace inverse. Valoarea finală se poate verifica prin Teorema Valorii Finale: $$y(\infty) = \lim_{s \to 0} s \cdot Y(s)$$.

**Pasul 1: Funcția de transfer**

$$H(s) = \frac{1.0}{1.0 s^{2} + 3.0 s + 2.0}$$

**Pasul 2: Calculul $$Y(s)$$ pentru intrare treaptă unitară $$U(s) = 1/s$$**

$$Y(s) = H(s) \cdot U(s) = \frac{1.0}{1.0 s^{2} + 3.0 s + 2.0} \cdot \frac{1}{s}$$

$$Y(s) = \frac{1.0}{1.0 s^{3} + 3.0 s^{2} + 2.0 s}$$

**Pasul 3: Expresia Y(s) în domeniul Laplace**

$$Y(s) = \frac{1.0}{1.0 s^{3} + 3.0 s^{2} + 2.0 s}$$

**Pasul 4: Factorizarea numitorului**

$$Y(s) = \frac{1.0}{2.0 s \left(0.5 s + 1.0\right) \left(1.0 s + 1.0\right)}$$

**Pasul 5: Descompunerea în fracții parțiale**

$$Y(s) = - \frac{1.0}{s + 1} + \frac{0.25}{0.5 s + 1.0} + \frac{0.5}{s}$$

**Pasul 6: Termenii descompunerii**

$$\text{Term: } \frac{0.25}{0.5 s + 1.0}$$

$$\text{Term: } \frac{0.5}{s}$$

$$\text{Term: } - \frac{1.0}{s + 1}$$

**Pasul 7: Transformata Laplace inversă**

$$y(t) = \mathcal{L}^{-1}\{- \frac{1.0}{s + 1} + \frac{0.25}{0.5 s + 1.0} + \frac{0.5}{s}\}$$

$$y(t) = 0.5 + 0.5 e^{- 2.0 t} - 1.0 e^{- 1.0 t}$$

**Pasul 8: Verificare prin Teorema Valorii Finale**

$$y(\infty) = \lim_{s \to 0} s \cdot Y(s) = \lim_{s \to 0} \frac{1.0}{1.0 s^{2} + 3.0 s + 2.0} = \frac{1}{2}$$

Valoarea finală a răspunsului la treaptă: $$y(\infty) = \frac{1}{2}$$.

**Concluzie:** Răspunsul la treaptă: $$y(t) = 0.5 + 0.5 e^{- 2.0 t} - 1.0 e^{- 1.0 t}$$


### Răspunsul la Impuls (Funcția Pondere) — sys_ss

> Răspunsul la impuls (funcția pondere) este $$h(t) = \mathcal{L}^{-1}\{H(s)\}$$. Reprezintă răspunsul sistemului la intrarea $$u(t) = \delta(t)$$, adică $$U(s) = 1$$.

**Pasul 1: Funcția de transfer**

$$H(s) = \frac{1.0}{1.0 s^{2} + 3.0 s + 2.0}$$

**Pasul 2: $$Y(s) = H(s) \cdot U(s) = H(s) \cdot 1 = H(s)$$**

$$Y(s) = \frac{1.0}{1.0 s^{2} + 3.0 s + 2.0}$$

**Pasul 3: Expresia H(s) în domeniul Laplace**

$$H(s) = \frac{1.0}{1.0 s^{2} + 3.0 s + 2.0}$$

**Pasul 4: Factorizarea numitorului**

$$H(s) = \frac{1.0}{2.0 \left(0.5 s + 1.0\right) \left(1.0 s + 1.0\right)}$$

**Pasul 5: Descompunerea în fracții parțiale**

$$H(s) = \frac{1.0}{s + 1} - \frac{0.5}{0.5 s + 1.0}$$

**Pasul 6: Termenii descompunerii**

$$\text{Term: } \frac{1.0}{s + 1}$$

$$\text{Term: } - \frac{0.5}{0.5 s + 1.0}$$

**Pasul 7: Transformata Laplace inversă**

$$h(t) = \mathcal{L}^{-1}\{\frac{1.0}{s + 1} - \frac{0.5}{0.5 s + 1.0}\}$$

$$h(t) = - 1.0 e^{- 2.0 t} + 1.0 e^{- 1.0 t}$$

**Concluzie:** Funcția pondere: $$h(t) = - 1.0 e^{- 2.0 t} + 1.0 e^{- 1.0 t}$$


### Eroarea Staționară — sys_ss

> Eroarea staționară măsoară diferența dintre referință și ieșire la regim permanent. Se calculează folosind Teorema Valorii Finale: $$e_{st} = \lim_{s \to 0} \frac{s \cdot R(s)}{1 + H_{des}(s)}$$. Tipul sistemului (numărul de integratori) determină capacitatea de urmărire.

**Pasul 1: Identificarea tipului sistemului**

$$H(s) = \frac{1.0}{1.0 s^{2} + 3.0 s + 2.0}$$

Sistemul are **0 integrator(i)** (pol(i) în $$s=0$$) → **Sistem de tip 0**.

**Pasul 2: Calculul constantelor de eroare**

$$k_p = \lim_{s \to 0} H(s) = \frac{1}{2}$$

$$k_v = \lim_{s \to 0} s \cdot H(s) = 0$$

$$k_a = \lim_{s \to 0} s^2 \cdot H(s) = 0$$

**Pasul 3: Eroarea staționară la treaptă unitară ($$R(s) = 1/s$$)**

$$e_{st,treapta} = \frac{1}{1 + k_p} = \frac{1}{1 + \frac{1}{2}} = \frac{2}{3}$$

Eroarea la treaptă: $$e_{st} = \frac{2}{3}$$.

**Pasul 4: Eroarea staționară la rampă unitară ($$R(s) = 1/s^2$$)**

$$e_{st,rampa} = \frac{1}{k_v} = \frac{1}{0} = \infty$$

Eroarea la rampă: $$e_{st} = \infty$$.

**Pasul 5: Eroarea staționară la parabolă ($$R(s) = 1/s^3$$)**

$$e_{st,parabola} = \frac{1}{k_a} = \frac{1}{0} = \infty$$

**Pasul 6: Rezumat erori staționare**

| Intrare | Eroare |\n|---------|--------|\n| Treaptă | $$\frac{2}{3}$$ |\n| Rampă | $$\infty$$ |\n| Parabolă | $$\infty$$ |

**Concluzie:** Sistem de **tip 0**: eroare la treaptă = $$\frac{2}{3}$$, eroare la rampă = $$\infty$$, eroare la parabolă = $$\infty$$.


### Performanțe Temporale — sys_ss

> Performanțele temporale caracterizează comportarea sistemului la intrare treaptă: suprareglajul ($$\sigma$$), timpul de vârf ($$t_{max}$$), timpul de stabilizare ($$t_s$$), timpul de creștere ($$t_r$$). Pentru sisteme de ordin II standard, aceste mărimi depind de factorul de amortizare $$\zeta$$ și pulsația naturală $$\omega_n$$.

**Pasul 1: Funcția de transfer**

$$H(s) = \frac{1.0}{1.0 s^{2} + 3.0 s + 2.0}$$

Sistem de ordin 2.

**Pasul 2: Comparare cu forma standard $$s^2 + 2\zeta\omega_n s + \omega_n^2$$**

$$\omega_n^2 = 2.0 \Rightarrow \omega_n = 1.4142135623731 \text{ rad/s}$$

$$2\zeta\omega_n = 3.0 \Rightarrow \zeta = 1.06066017177982$$

$$k = 0.5$$

**Pasul 3: Clasificarea regimului**

$$\zeta = 1.06066017177982$$

Regim: **supraamortizat (2 poli reali distincți)**.

**Concluzie:** Sistem de ordin II (supraamortizat (2 poli reali distincți)): $$\zeta = 1.06066017177982$$, $$\omega_n = 1.4142135623731$$ rad/s.


### Analiza în Frecvență — sys_ss

> Analiza în frecvență studiază comportarea sistemului la intrări sinusoidale. Diagrama Bode reprezintă modulul ($$|H(j\omega)|$$ în dB) și faza ($$\angle H(j\omega)$$) în funcție de pulsație. Marginile de stabilitate (câștig și fază) indică robustețea.

**Pasul 1: Funcția de transfer în frecvență $$H(j\omega)$$**

$$H(s) = \frac{1.0}{1.0 s^{2} + 3.0 s + 2.0}$$

$$H(j\omega) = \frac{1.0}{- 1.0 \omega^{2} + 3.0 i \omega + 2.0}$$

**Pasul 2: Modulul și faza**

$$|H(j\omega)| = \frac{1.0}{\sqrt{1.0 \omega^{4} + 5.0 \omega^{2} + 4.0}}$$

$$\angle H(j\omega) = \arctan\frac{\text{Im}}{\text{Re}} = \operatorname{atan}_{2}{\left(- \frac{3.0 \omega}{1.0 \omega^{4} + 5.0 \omega^{2} + 4.0},\frac{2.0 - 1.0 \omega^{2}}{1.0 \omega^{4} + 5.0 \omega^{2} + 4.0} \right)}$$

**Pasul 3: Câștiguri limită**

$$|H(j \cdot 0)| = \frac{1}{2}$$

$$|H(j \cdot \infty)| = 0$$

Câștig la frecvență joasă: $$\frac{1}{2}$$ (trece-jos).

**Pasul 4: Frecvențele de frângere**

$$\omega_{p,1} = |-2.0| = 2.0 \text{ rad/s (pol)}$$

$$\omega_{p,2} = |-1.0| = 1.0 \text{ rad/s (pol)}$$

La fiecare frecvență de frângere, panta diagramei Bode se modifică cu ±20 dB/dec.

**Pasul 5: Marginile de stabilitate**

Marginea de câștig ($$G_m$$) și marginea de fază ($$P_m$$) se determină din diagramele Bode. Valorile exacte sunt calculate numeric și afișate pe grafic.

**Concluzie:** Analiza în frecvență completă. Câștig static: $$\frac{1}{2}$$. Consultați diagramele Bode și Nyquist pentru detalii.


### Locul Rădăcinilor — sys_ss

> Locul rădăcinilor (Root Locus) arată traiectoria polilor sistemului în buclă închisă pe măsură ce câștigul $$k$$ variază de la $$0$$ la $$\infty$$. Regulile de trasare: ramurile pleacă din polii buclei deschise și ajung în zerouri (sau la infinit pe asimptote).

**Pasul 1: Polii și zerourile sistemului în buclă deschisă**

$$\text{Poli } (n=2): p_{1} = -2.0, p_{2} = -1.0$$

$$\text{Zerouri } (m=0): \text{nu are}$$

**Pasul 2: Numărul de ramuri**

$$\text{Număr ramuri} = n = 2$$

2 ramuri pleacă din poli; 0 ajung în zerouri, 2 merg la infinit.

**Pasul 3: Asimptotele locului rădăcinilor**

$$n - m = 2$$

$$\sigma_a = \frac{\sum Re(p_i) - \sum Re(z_i)}{n-m} = \frac{-3.0 - 0}{2} = -1.5$$

$$\theta_k = \frac{(2k+1) \cdot 180°}{2}: 90°, 270°$$

Centrul asimptotelor: $$\sigma_a = -1.5$$.

**Pasul 4: Segmente pe axa reală**

$$\text{Singularități reale: } -1.0, -2.0$$

Un punct pe axa reală aparține LR dacă la dreapta sa se află un număr impar de poli și zerouri reale.

**Pasul 5: Punctele de desprindere (breakaway/break-in)**

$$\frac{d}{ds}\left(\frac{-P(s)}{Z(s)}\right) = 0$$

$$\text{Soluții: } -1.5$$

Puncte reale candidate: -1.5. Se verifică dacă aparțin segmentelor LR de pe axa reală.

**Pasul 6: Intersecția cu axa $$j\omega$$**

Se determină prin criteriul Routh-Hurwitz aplicat polinomului caracteristic al buclei închise, identificând valoarea lui $$k$$ pentru care un rând devine zero.

**Concluzie:** Locul rădăcinilor are 2 ramuri, pleacă din 2 poli și ajunge în 0 zerouri + 2 asimptote.


### Analiza în Spațiul Stărilor — sys_ss

> Analiza în spațiul stărilor verifică proprietățile structurale ale sistemului: controlabilitatea (posibilitatea de a duce sistemul în orice stare prin intrare), observabilitatea (posibilitatea de a determina starea din ieșire) și minimalitatea (realizare de ordin minim, echivalentă cu controlabilitate + observabilitate simultane).

**Pasul 1: Matricele spațiului stărilor (date)**

$$A = \left[\begin{matrix}0.0 & 1.0\\-2.0 & -3.0\end{matrix}\right]$$

$$B = \left[\begin{matrix}0.0\\1.0\end{matrix}\right]$$

$$C = \left[\begin{matrix}1.0 & 0.0\end{matrix}\right]$$

$$D = \left[\begin{matrix}0.0\end{matrix}\right]$$

**Pasul 2: Verificarea controlabilității**

$$Q_c = [B \quad AB \quad \dots \quad A^{1}B] = \left[\begin{matrix}0.0 & 1.0\\1.0 & -3.0\end{matrix}\right]$$

$$\det(Q_c) = -1.0$$

$$\text{rang}(Q_c) = 2$$

rang($$Q_c$$) = 2 = 2 (ordinul sistemului). Sistemul **este controlabil**.

**Pasul 3: Verificarea observabilității**

$$Q_o = \begin{bmatrix} C \\ CA \\ \vdots \\ CA^{1} \end{bmatrix} = \left[\begin{matrix}1.0 & 0.0\\0 & 1.0\end{matrix}\right]$$

$$\det(Q_o) = 1.0$$

$$\text{rang}(Q_o) = 2$$

rang($$Q_o$$) = 2 = 2 (ordinul sistemului). Sistemul **este observabil**.

**Pasul 4: Verificarea minimalității**

Sistemul **este minimal** (controlabil: da, observabil: da).

**Pasul 5: Forma Canonică de Control (FCC)**

$$A_{FCC} = \left[\begin{matrix}0 & 1\\-2.0 & -3.0\end{matrix}\right]$$

$$B_{FCC} = \left[\begin{matrix}0\\1\end{matrix}\right]$$

$$C_{FCC} = \left[\begin{matrix}1.0 & 0\end{matrix}\right]$$

$$D_{FCC} = \left[\begin{matrix}0\end{matrix}\right]$$

**Pasul 6: Forma Canonică de Observare (FCO)**

$$A_{FCO} = A_{FCC}^T = \left[\begin{matrix}0 & -2.0\\1 & -3.0\end{matrix}\right]$$

$$B_{FCO} = C_{FCC}^T = \left[\begin{matrix}1.0\\0\end{matrix}\right]$$

$$C_{FCO} = B_{FCC}^T = \left[\begin{matrix}0 & 1\end{matrix}\right]$$

$$D_{FCO} = \left[\begin{matrix}0\end{matrix}\right]$$

**Concluzie:** Sistemul de ordin 2 este controlabil și observabil — realizare minimală.


---
## Sistemul `H_zpk`

### Analiza Polilor și Zerourilor — H_zpk

> Polii sunt valorile lui $s$ pentru care numitorul funcției de transfer se anulează. Zerourile sunt valorile lui $s$ pentru care numărătorul se anulează. Polii determină stabilitatea și caracterul răspunsului, iar zerourile influențează amplitudinea componentelor.

**Pasul 1: Funcția de transfer**

$$H(s) = \frac{5 s + 10}{s^{3} + 4 s^{2} + 3 s}$$

**Pasul 2: Calculul polilor (rădăcinile numitorului)**

$$\text{Denominator: } s^{3} + 4 s^{2} + 3 s = 0$$

$$p_{1} = 0$$

$$p_{2} = -1$$

$$p_{3} = -3$$

$$p_{1} = 0$$ — real, pe axa imaginară (la limita stabilității)
$$p_{2} = -1$$ — real, stabil (semiplanul stâng)
$$p_{3} = -3$$ — real, stabil (semiplanul stâng)

**Pasul 3: Calculul zerourilor (rădăcinile numărătorului)**

$$\text{Numerator: } 5 s + 10 = 0$$

$$z_{1} = -2$$

**Pasul 4: Clasificarea stabilității externe (BIBO)**

**La limita stabilității externe** — 1 pol(i) pe axa imaginară.

**Pasul 5: Clasificarea regimului de funcționare**

Regim: **aperiodic amortizat + integrator (pol în origine)**.

**Concluzie:** Sistemul are 3 pol(i) și 1 zero(uri). **La limita stabilității externe** — 1 pol(i) pe axa imaginară. Regim: **aperiodic amortizat + integrator (pol în origine)**.


### Analiza Stabilității — H_zpk

> Criteriul Routh-Hurwitz determină numărul de poli cu parte reală pozitivă (instabili) fără a calcula explicit polii. Se construiește un tabel din coeficienții polinomului caracteristic, iar numărul de schimbări de semn pe prima coloană indică numărul de poli instabili.

**Pasul 1: Polinomul caracteristic**

$$P(s) = s^{3} + 4 s^{2} + 3 s$$

Grad: 3. Coeficienți: ['1', '4', '3', '0'].

**Pasul 2: Verificarea condiției necesare**

Condiție necesară îndeplinită: toți coeficienții sunt prezenți și au același semn. Se continuă cu verificarea prin tabelul Routh.

**Pasul 3: Construcția tabelului Routh-Hurwitz**

$$\begin{array}{c|cc}
s^{3} & 1 & 3 \\
s^{2} & 4 & 0 \\
s^{1} & 3 & 0 \\
s^{0} & 0 & 0 \\
\end{array}$$

**Pasul 4: Interpretarea tabelului**

Nu există schimbări de semn pe prima coloană. **Sistemul este stabil.**

**Concluzie:** Sistemul este **stabil**.


### Răspunsul la Treaptă Unitară — H_zpk

> Răspunsul la treaptă unitară se obține calculând $$Y(s) = H(s) \cdot \frac{1}{s}$$, urmat de descompunerea în fracții parțiale și aplicarea transformatei Laplace inverse. Valoarea finală se poate verifica prin Teorema Valorii Finale: $$y(\infty) = \lim_{s \to 0} s \cdot Y(s)$$.

**Pasul 1: Funcția de transfer**

$$H(s) = \frac{5 s + 10}{s^{3} + 4 s^{2} + 3 s}$$

**Pasul 2: Calculul $$Y(s)$$ pentru intrare treaptă unitară $$U(s) = 1/s$$**

$$Y(s) = H(s) \cdot U(s) = \frac{5 s + 10}{s^{3} + 4 s^{2} + 3 s} \cdot \frac{1}{s}$$

$$Y(s) = \frac{5 s + 10}{s^{4} + 4 s^{3} + 3 s^{2}}$$

**Pasul 3: Expresia Y(s) în domeniul Laplace**

$$Y(s) = \frac{5 s + 10}{s^{4} + 4 s^{3} + 3 s^{2}}$$

**Pasul 4: Factorizarea numitorului**

$$Y(s) = \frac{5 s + 10}{s^{2} \left(s + 1\right) \left(s + 3\right)}$$

**Pasul 5: Descompunerea în fracții parțiale**

$$Y(s) = \frac{5}{18 \left(s + 3\right)} + \frac{5}{2 \left(s + 1\right)} - \frac{25}{9 s} + \frac{10}{3 s^{2}}$$

**Pasul 6: Termenii descompunerii**

$$\text{Term: } - \frac{25}{9 s}$$

$$\text{Term: } \frac{5}{2 \left(s + 1\right)}$$

$$\text{Term: } \frac{5}{18 \left(s + 3\right)}$$

$$\text{Term: } \frac{10}{3 s^{2}}$$

**Pasul 7: Transformata Laplace inversă**

$$y(t) = \mathcal{L}^{-1}\{\frac{5}{18 \left(s + 3\right)} + \frac{5}{2 \left(s + 1\right)} - \frac{25}{9 s} + \frac{10}{3 s^{2}}\}$$

$$y(t) = \frac{10 t}{3} - \frac{25}{9} + \frac{5 e^{- t}}{2} + \frac{5 e^{- 3 t}}{18}$$

**Pasul 8: Verificare Teorema Valorii Finale**

TVF nu se aplică — sistemul este instabil.

**Concluzie:** Răspunsul la treaptă: $$y(t) = \frac{10 t}{3} - \frac{25}{9} + \frac{5 e^{- t}}{2} + \frac{5 e^{- 3 t}}{18}$$


### Răspunsul la Impuls (Funcția Pondere) — H_zpk

> Răspunsul la impuls (funcția pondere) este $$h(t) = \mathcal{L}^{-1}\{H(s)\}$$. Reprezintă răspunsul sistemului la intrarea $$u(t) = \delta(t)$$, adică $$U(s) = 1$$.

**Pasul 1: Funcția de transfer**

$$H(s) = \frac{5 s + 10}{s^{3} + 4 s^{2} + 3 s}$$

**Pasul 2: $$Y(s) = H(s) \cdot U(s) = H(s) \cdot 1 = H(s)$$**

$$Y(s) = \frac{5 s + 10}{s^{3} + 4 s^{2} + 3 s}$$

**Pasul 3: Expresia H(s) în domeniul Laplace**

$$H(s) = \frac{5 s + 10}{s^{3} + 4 s^{2} + 3 s}$$

**Pasul 4: Factorizarea numitorului**

$$H(s) = \frac{5 s + 10}{s \left(s + 1\right) \left(s + 3\right)}$$

**Pasul 5: Descompunerea în fracții parțiale**

$$H(s) = - \frac{5}{6 \left(s + 3\right)} - \frac{5}{2 \left(s + 1\right)} + \frac{10}{3 s}$$

**Pasul 6: Termenii descompunerii**

$$\text{Term: } - \frac{5}{2 \left(s + 1\right)}$$

$$\text{Term: } - \frac{5}{6 \left(s + 3\right)}$$

$$\text{Term: } \frac{10}{3 s}$$

**Pasul 7: Transformata Laplace inversă**

$$h(t) = \mathcal{L}^{-1}\{- \frac{5}{6 \left(s + 3\right)} - \frac{5}{2 \left(s + 1\right)} + \frac{10}{3 s}\}$$

$$h(t) = \frac{10}{3} - \frac{5 e^{- t}}{2} - \frac{5 e^{- 3 t}}{6}$$

**Concluzie:** Funcția pondere: $$h(t) = \frac{10}{3} - \frac{5 e^{- t}}{2} - \frac{5 e^{- 3 t}}{6}$$


### Eroarea Staționară — H_zpk

> Eroarea staționară măsoară diferența dintre referință și ieșire la regim permanent. Se calculează folosind Teorema Valorii Finale: $$e_{st} = \lim_{s \to 0} \frac{s \cdot R(s)}{1 + H_{des}(s)}$$. Tipul sistemului (numărul de integratori) determină capacitatea de urmărire.

**Pasul 1: Identificarea tipului sistemului**

$$H(s) = \frac{5 s + 10}{s^{3} + 4 s^{2} + 3 s}$$

Sistemul are **1 integrator(i)** (pol(i) în $$s=0$$) → **Sistem de tip 1**.

**Pasul 2: Calculul constantelor de eroare**

$$k_p = \lim_{s \to 0} H(s) = \infty$$

$$k_v = \lim_{s \to 0} s \cdot H(s) = \frac{10}{3}$$

$$k_a = \lim_{s \to 0} s^2 \cdot H(s) = 0$$

**Pasul 3: Eroarea staționară la treaptă unitară ($$R(s) = 1/s$$)**

$$e_{st,treapta} = \frac{1}{1 + k_p} = \frac{1}{1 + \infty} = 0$$

Eroarea la treaptă: $$e_{st} = 0$$. Sistemul urmărește perfect treapta.

**Pasul 4: Eroarea staționară la rampă unitară ($$R(s) = 1/s^2$$)**

$$e_{st,rampa} = \frac{1}{k_v} = \frac{1}{\frac{10}{3}} = \frac{3}{10}$$

Eroarea la rampă: $$e_{st} = \frac{3}{10}$$.

**Pasul 5: Eroarea staționară la parabolă ($$R(s) = 1/s^3$$)**

$$e_{st,parabola} = \frac{1}{k_a} = \frac{1}{0} = \infty$$

**Pasul 6: Rezumat erori staționare**

| Intrare | Eroare |\n|---------|--------|\n| Treaptă | $$0$$ |\n| Rampă | $$\frac{3}{10}$$ |\n| Parabolă | $$\infty$$ |

**Concluzie:** Sistem de **tip 1**: eroare la treaptă = $$0$$, eroare la rampă = $$\frac{3}{10}$$, eroare la parabolă = $$\infty$$.


### Performanțe Temporale — H_zpk

> Performanțele temporale caracterizează comportarea sistemului la intrare treaptă: suprareglajul ($$\sigma$$), timpul de vârf ($$t_{max}$$), timpul de stabilizare ($$t_s$$), timpul de creștere ($$t_r$$). Pentru sisteme de ordin II standard, aceste mărimi depind de factorul de amortizare $$\zeta$$ și pulsația naturală $$\omega_n$$.

**Pasul 1: Funcția de transfer**

$$H(s) = \frac{5 s + 10}{s^{3} + 4 s^{2} + 3 s}$$

Sistem de ordin 3.

**Pasul 2: Polul dominant**

$$p_{dom} = -1$$

Polul dominant determină aproximativ comportarea tranzitorie. Timp de stabilizare estimat: $t_s \approx 4/|\text{Re}(p_{dom})| = 4$ s.

**Concluzie:** Sistem de ordin 3. Polul dominant: $$-1$$. Timp de stabilizare estimat: $$\approx 4$$ s.


### Analiza în Frecvență — H_zpk

> Analiza în frecvență studiază comportarea sistemului la intrări sinusoidale. Diagrama Bode reprezintă modulul ($$|H(j\omega)|$$ în dB) și faza ($$\angle H(j\omega)$$) în funcție de pulsație. Marginile de stabilitate (câștig și fază) indică robustețea.

**Pasul 1: Funcția de transfer în frecvență $$H(j\omega)$$**

$$H(s) = \frac{5 s + 10}{s^{3} + 4 s^{2} + 3 s}$$

$$H(j\omega) = \frac{5 \left(- \omega + 2 i\right)}{\omega \left(\omega^{2} - 4 i \omega - 3\right)}$$

**Pasul 2: Modulul și faza**

$$|H(j\omega)| = \frac{5 \sqrt{\omega^{6} + 14 \omega^{4} + 49 \omega^{2} + 36}}{\omega \left(\omega^{4} + 10 \omega^{2} + 9\right)}$$

$$\angle H(j\omega) = \arctan\frac{\text{Im}}{\text{Re}} = \operatorname{atan}{\left(\frac{2 \left(\omega^{2} + 3\right)}{\omega \left(\omega^{2} + 5\right)} \right)} - \pi$$

**Pasul 3: Câștiguri limită**

$$|H(j \cdot 0)| = \infty$$

$$|H(j \cdot \infty)| = 0$$

Câștig la frecvență joasă: $$\infty$$ (trece-jos).

**Pasul 4: Frecvențele de frângere**

$$\omega_{p,2} = |-1| = 1 \text{ rad/s (pol)}$$

$$\omega_{p,3} = |-3| = 3 \text{ rad/s (pol)}$$

$$\omega_{z,1} = |-2| = 2 \text{ rad/s (zero)}$$

La fiecare frecvență de frângere, panta diagramei Bode se modifică cu ±20 dB/dec.

**Pasul 5: Marginile de stabilitate**

Marginea de câștig ($$G_m$$) și marginea de fază ($$P_m$$) se determină din diagramele Bode. Valorile exacte sunt calculate numeric și afișate pe grafic.

**Concluzie:** Analiza în frecvență completă. Câștig static: $$\infty$$. Consultați diagramele Bode și Nyquist pentru detalii.


### Locul Rădăcinilor — H_zpk

> Locul rădăcinilor (Root Locus) arată traiectoria polilor sistemului în buclă închisă pe măsură ce câștigul $$k$$ variază de la $$0$$ la $$\infty$$. Regulile de trasare: ramurile pleacă din polii buclei deschise și ajung în zerouri (sau la infinit pe asimptote).

**Pasul 1: Polii și zerourile sistemului în buclă deschisă**

$$\text{Poli } (n=3): p_{1} = 0, p_{2} = -1, p_{3} = -3$$

$$\text{Zerouri } (m=1): z_{1} = -2$$

**Pasul 2: Numărul de ramuri**

$$\text{Număr ramuri} = n = 3$$

3 ramuri pleacă din poli; 1 ajung în zerouri, 2 merg la infinit.

**Pasul 3: Asimptotele locului rădăcinilor**

$$n - m = 2$$

$$\sigma_a = \frac{\sum Re(p_i) - \sum Re(z_i)}{n-m} = \frac{-4 - -2}{2} = -1$$

$$\theta_k = \frac{(2k+1) \cdot 180°}{2}: 90°, 270°$$

Centrul asimptotelor: $$\sigma_a = -1$$.

**Pasul 4: Segmente pe axa reală**

$$\text{Singularități reale: } 0, -1, -2, -3$$

Un punct pe axa reală aparține LR dacă la dreapta sa se află un număr impar de poli și zerouri reale.

**Pasul 5: Punctele de desprindere (breakaway/break-in)**

$$\frac{d}{ds}\left(\frac{-P(s)}{Z(s)}\right) = 0$$

$$\text{Soluții: } - \frac{5}{3} + \left(- \frac{1}{2} - \frac{\sqrt{3} i}{2}\right) \sqrt[3]{\frac{\sqrt{93}}{18} + \frac{29}{54}} + \frac{1}{9 \left(- \frac{1}{2} - \frac{\sqrt{3} i}{2}\right) \sqrt[3]{\frac{\sqrt{93}}{18} + \frac{29}{54}}}, - \frac{5}{3} + \frac{1}{9 \left(- \frac{1}{2} + \frac{\sqrt{3} i}{2}\right) \sqrt[3]{\frac{\sqrt{93}}{18} + \frac{29}{54}}} + \left(- \frac{1}{2} + \frac{\sqrt{3} i}{2}\right) \sqrt[3]{\frac{\sqrt{93}}{18} + \frac{29}{54}}, - \frac{5}{3} + \frac{1}{9 \sqrt[3]{\frac{\sqrt{93}}{18} + \frac{29}{54}}} + \sqrt[3]{\frac{\sqrt{93}}{18} + \frac{29}{54}}$$

Puncte reale candidate: - \frac{5}{3} + \frac{1}{9 \sqrt[3]{\frac{\sqrt{93}}{18} + \frac{29}{54}}} + \sqrt[3]{\frac{\sqrt{93}}{18} + \frac{29}{54}}. Se verifică dacă aparțin segmentelor LR de pe axa reală.

**Pasul 6: Intersecția cu axa $$j\omega$$**

Se determină prin criteriul Routh-Hurwitz aplicat polinomului caracteristic al buclei închise, identificând valoarea lui $$k$$ pentru care un rând devine zero.

**Concluzie:** Locul rădăcinilor are 3 ramuri, pleacă din 3 poli și ajunge în 1 zerouri + 2 asimptote.


### Analiza în Spațiul Stărilor — H_zpk

> Analiza în spațiul stărilor verifică proprietățile structurale ale sistemului: controlabilitatea (posibilitatea de a duce sistemul în orice stare prin intrare), observabilitatea (posibilitatea de a determina starea din ieșire) și minimalitatea (realizare de ordin minim, echivalentă cu controlabilitate + observabilitate simultane).

**Pasul 1: Matricele spațiului stărilor (Forma Canonică de Control)**

$$A = \left[\begin{matrix}0 & 1 & 0\\0 & 0 & 1\\0 & -3 & -4\end{matrix}\right]$$

$$B = \left[\begin{matrix}0\\0\\1\end{matrix}\right]$$

$$C = \left[\begin{matrix}10 & 5 & 0\end{matrix}\right]$$

$$D = \left[\begin{matrix}0\end{matrix}\right]$$

Matricele au fost obținute prin conversia TF → FCC.

**Pasul 2: Verificarea controlabilității**

$$Q_c = [B \quad AB \quad \dots \quad A^{2}B] = \left[\begin{matrix}0 & 0 & 1\\0 & 1 & -4\\1 & -4 & 13\end{matrix}\right]$$

$$\det(Q_c) = -1$$

$$\text{rang}(Q_c) = 3$$

rang($$Q_c$$) = 3 = 3 (ordinul sistemului). Sistemul **este controlabil**.

**Pasul 3: Verificarea observabilității**

$$Q_o = \begin{bmatrix} C \\ CA \\ \vdots \\ CA^{2} \end{bmatrix} = \left[\begin{matrix}10 & 5 & 0\\0 & 10 & 5\\0 & -15 & -10\end{matrix}\right]$$

$$\det(Q_o) = -250$$

$$\text{rang}(Q_o) = 3$$

rang($$Q_o$$) = 3 = 3 (ordinul sistemului). Sistemul **este observabil**.

**Pasul 4: Verificarea minimalității**

Sistemul **este minimal** (controlabil: da, observabil: da).

**Pasul 5: Forma Canonică de Control (FCC)**

$$A_{FCC} = \left[\begin{matrix}0 & 1 & 0\\0 & 0 & 1\\0 & -3 & -4\end{matrix}\right]$$

$$B_{FCC} = \left[\begin{matrix}0\\0\\1\end{matrix}\right]$$

$$C_{FCC} = \left[\begin{matrix}10 & 5 & 0\end{matrix}\right]$$

$$D_{FCC} = \left[\begin{matrix}0\end{matrix}\right]$$

**Pasul 6: Forma Canonică de Observare (FCO)**

$$A_{FCO} = A_{FCC}^T = \left[\begin{matrix}0 & 0 & 0\\1 & 0 & -3\\0 & 1 & -4\end{matrix}\right]$$

$$B_{FCO} = C_{FCC}^T = \left[\begin{matrix}10\\5\\0\end{matrix}\right]$$

$$C_{FCO} = B_{FCC}^T = \left[\begin{matrix}0 & 0 & 1\end{matrix}\right]$$

$$D_{FCO} = \left[\begin{matrix}0\end{matrix}\right]$$

**Concluzie:** Sistemul de ordin 3 este controlabil și observabil — realizare minimală.


---
## Sistemul `G1`

### Analiza Polilor și Zerourilor — G1

> Polii sunt valorile lui $s$ pentru care numitorul funcției de transfer se anulează. Zerourile sunt valorile lui $s$ pentru care numărătorul se anulează. Polii determină stabilitatea și caracterul răspunsului, iar zerourile influențează amplitudinea componentelor.

**Pasul 1: Funcția de transfer**

$$H(s) = \frac{1}{s + 1}$$

**Pasul 2: Calculul polilor (rădăcinile numitorului)**

$$\text{Denominator: } s + 1 = 0$$

$$p_{1} = -1$$

$$p_{1} = -1$$ — real, stabil (semiplanul stâng)

**Pasul 3: Calculul zerourilor**

Sistemul nu are zerouri finite.

**Pasul 4: Clasificarea stabilității externe (BIBO)**

**Extern stabil** (BIBO stabil) — toți polii în semiplanul stâng.

**Pasul 5: Clasificarea regimului de funcționare**

Regim: **aperiodic amortizat**.

**Concluzie:** Sistemul are 1 pol(i) și 0 zero(uri). **Extern stabil** (BIBO stabil) — toți polii în semiplanul stâng. Regim: **aperiodic amortizat**.


### Analiza Stabilității — G1

> Criteriul Routh-Hurwitz determină numărul de poli cu parte reală pozitivă (instabili) fără a calcula explicit polii. Se construiește un tabel din coeficienții polinomului caracteristic, iar numărul de schimbări de semn pe prima coloană indică numărul de poli instabili.

**Pasul 1: Polinomul caracteristic**

$$P(s) = s + 1$$

Grad: 1. Coeficienți: ['1', '1'].

**Pasul 2: Verificarea condiției necesare**

Condiție necesară îndeplinită: toți coeficienții sunt prezenți și au același semn. Se continuă cu verificarea prin tabelul Routh.

**Pasul 3: Construcția tabelului Routh-Hurwitz**

$$\begin{array}{c|c}
s^{1} & 1 \\
s^{0} & 1 \\
\end{array}$$

**Pasul 4: Interpretarea tabelului**

Nu există schimbări de semn pe prima coloană. **Sistemul este stabil.**

**Concluzie:** Sistemul este **stabil**.


### Răspunsul la Treaptă Unitară — G1

> Răspunsul la treaptă unitară se obține calculând $$Y(s) = H(s) \cdot \frac{1}{s}$$, urmat de descompunerea în fracții parțiale și aplicarea transformatei Laplace inverse. Valoarea finală se poate verifica prin Teorema Valorii Finale: $$y(\infty) = \lim_{s \to 0} s \cdot Y(s)$$.

**Pasul 1: Funcția de transfer**

$$H(s) = \frac{1}{s + 1}$$

**Pasul 2: Calculul $$Y(s)$$ pentru intrare treaptă unitară $$U(s) = 1/s$$**

$$Y(s) = H(s) \cdot U(s) = \frac{1}{s + 1} \cdot \frac{1}{s}$$

$$Y(s) = \frac{1}{s^{2} + s}$$

**Pasul 3: Expresia Y(s) în domeniul Laplace**

$$Y(s) = \frac{1}{s^{2} + s}$$

**Pasul 4: Factorizarea numitorului**

$$Y(s) = \frac{1}{s \left(s + 1\right)}$$

**Pasul 5: Descompunerea în fracții parțiale**

$$Y(s) = - \frac{1}{s + 1} + \frac{1}{s}$$

**Pasul 6: Termenii descompunerii**

$$\text{Term: } \frac{1}{s}$$

$$\text{Term: } - \frac{1}{s + 1}$$

**Pasul 7: Transformata Laplace inversă**

$$y(t) = \mathcal{L}^{-1}\{- \frac{1}{s + 1} + \frac{1}{s}\}$$

$$y(t) = 1 - e^{- t}$$

**Pasul 8: Verificare prin Teorema Valorii Finale**

$$y(\infty) = \lim_{s \to 0} s \cdot Y(s) = \lim_{s \to 0} \frac{1}{s + 1} = 1$$

Valoarea finală a răspunsului la treaptă: $$y(\infty) = 1$$.

**Concluzie:** Răspunsul la treaptă: $$y(t) = 1 - e^{- t}$$


### Răspunsul la Impuls (Funcția Pondere) — G1

> Răspunsul la impuls (funcția pondere) este $$h(t) = \mathcal{L}^{-1}\{H(s)\}$$. Reprezintă răspunsul sistemului la intrarea $$u(t) = \delta(t)$$, adică $$U(s) = 1$$.

**Pasul 1: Funcția de transfer**

$$H(s) = \frac{1}{s + 1}$$

**Pasul 2: $$Y(s) = H(s) \cdot U(s) = H(s) \cdot 1 = H(s)$$**

$$Y(s) = \frac{1}{s + 1}$$

**Pasul 3: Expresia H(s) în domeniul Laplace**

$$H(s) = \frac{1}{s + 1}$$

**Pasul 4: Factorizarea numitorului**

$$H(s) = \frac{1}{s + 1}$$

**Pasul 5: Descompunerea în fracții parțiale**

$$H(s) = \frac{1}{s + 1}$$

**Pasul 6: Transformata Laplace inversă**

$$h(t) = \mathcal{L}^{-1}\{\frac{1}{s + 1}\}$$

$$h(t) = e^{- t}$$

**Concluzie:** Funcția pondere: $$h(t) = e^{- t}$$


### Eroarea Staționară — G1

> Eroarea staționară măsoară diferența dintre referință și ieșire la regim permanent. Se calculează folosind Teorema Valorii Finale: $$e_{st} = \lim_{s \to 0} \frac{s \cdot R(s)}{1 + H_{des}(s)}$$. Tipul sistemului (numărul de integratori) determină capacitatea de urmărire.

**Pasul 1: Identificarea tipului sistemului**

$$H(s) = \frac{1}{s + 1}$$

Sistemul are **0 integrator(i)** (pol(i) în $$s=0$$) → **Sistem de tip 0**.

**Pasul 2: Calculul constantelor de eroare**

$$k_p = \lim_{s \to 0} H(s) = 1$$

$$k_v = \lim_{s \to 0} s \cdot H(s) = 0$$

$$k_a = \lim_{s \to 0} s^2 \cdot H(s) = 0$$

**Pasul 3: Eroarea staționară la treaptă unitară ($$R(s) = 1/s$$)**

$$e_{st,treapta} = \frac{1}{1 + k_p} = \frac{1}{1 + 1} = \frac{1}{2}$$

Eroarea la treaptă: $$e_{st} = \frac{1}{2}$$.

**Pasul 4: Eroarea staționară la rampă unitară ($$R(s) = 1/s^2$$)**

$$e_{st,rampa} = \frac{1}{k_v} = \frac{1}{0} = \infty$$

Eroarea la rampă: $$e_{st} = \infty$$.

**Pasul 5: Eroarea staționară la parabolă ($$R(s) = 1/s^3$$)**

$$e_{st,parabola} = \frac{1}{k_a} = \frac{1}{0} = \infty$$

**Pasul 6: Rezumat erori staționare**

| Intrare | Eroare |\n|---------|--------|\n| Treaptă | $$\frac{1}{2}$$ |\n| Rampă | $$\infty$$ |\n| Parabolă | $$\infty$$ |

**Concluzie:** Sistem de **tip 0**: eroare la treaptă = $$\frac{1}{2}$$, eroare la rampă = $$\infty$$, eroare la parabolă = $$\infty$$.


### Performanțe Temporale — G1

> Performanțele temporale caracterizează comportarea sistemului la intrare treaptă: suprareglajul ($$\sigma$$), timpul de vârf ($$t_{max}$$), timpul de stabilizare ($$t_s$$), timpul de creștere ($$t_r$$). Pentru sisteme de ordin II standard, aceste mărimi depind de factorul de amortizare $$\zeta$$ și pulsația naturală $$\omega_n$$.

**Pasul 1: Funcția de transfer**

$$H(s) = \frac{1}{s + 1}$$

Sistem de ordin 1.

**Pasul 2: Identificarea parametrilor de ordin I**

$$H(s) = \frac{k}{\tau s + 1}$$

$$\tau = 1 \text{ s}$$

$$k = 1$$

**Pasul 3: Performanțe temporale**

$$\text{Static gain: } k = 1$$

$$\text{Time constant: } \tau = 1 \text{ s}$$

$$\text{Rise time (2%): } t_r = 4\tau = 4 \text{ s}$$

$$\text{Slope at origin: } k/\tau = 1$$

Sistemul atinge 63% din valoarea finală la $$t = \tau = 1$$ s și se stabilizează (±2%) la $$t_r = 4$$ s.

**Concluzie:** Sistem de ordin I: $$k = 1$$, $$\tau = 1$$ s, $$t_r = 4$$ s. Fără suprareglaj.


### Analiza în Frecvență — G1

> Analiza în frecvență studiază comportarea sistemului la intrări sinusoidale. Diagrama Bode reprezintă modulul ($$|H(j\omega)|$$ în dB) și faza ($$\angle H(j\omega)$$) în funcție de pulsație. Marginile de stabilitate (câștig și fază) indică robustețea.

**Pasul 1: Funcția de transfer în frecvență $$H(j\omega)$$**

$$H(s) = \frac{1}{s + 1}$$

$$H(j\omega) = \frac{1}{i \omega + 1}$$

**Pasul 2: Modulul și faza**

$$|H(j\omega)| = \frac{1}{\sqrt{\omega^{2} + 1}}$$

$$\angle H(j\omega) = \arctan\frac{\text{Im}}{\text{Re}} = - \operatorname{atan}{\left(\omega \right)}$$

**Pasul 3: Câștiguri limită**

$$|H(j \cdot 0)| = 1$$

$$|H(j \cdot \infty)| = 0$$

Câștig la frecvență joasă: $$1$$ (trece-jos).

**Pasul 4: Frecvențele de frângere**

$$\omega_{p,1} = |-1| = 1 \text{ rad/s (pol)}$$

La fiecare frecvență de frângere, panta diagramei Bode se modifică cu ±20 dB/dec.

**Pasul 5: Marginile de stabilitate**

Marginea de câștig ($$G_m$$) și marginea de fază ($$P_m$$) se determină din diagramele Bode. Valorile exacte sunt calculate numeric și afișate pe grafic.

**Concluzie:** Analiza în frecvență completă. Câștig static: $$1$$. Consultați diagramele Bode și Nyquist pentru detalii.


### Locul Rădăcinilor — G1

> Locul rădăcinilor (Root Locus) arată traiectoria polilor sistemului în buclă închisă pe măsură ce câștigul $$k$$ variază de la $$0$$ la $$\infty$$. Regulile de trasare: ramurile pleacă din polii buclei deschise și ajung în zerouri (sau la infinit pe asimptote).

**Pasul 1: Polii și zerourile sistemului în buclă deschisă**

$$\text{Poli } (n=1): p_{1} = -1$$

$$\text{Zerouri } (m=0): \text{nu are}$$

**Pasul 2: Numărul de ramuri**

$$\text{Număr ramuri} = n = 1$$

1 ramuri pleacă din poli; 0 ajung în zerouri, 1 merg la infinit.

**Pasul 3: Asimptotele locului rădăcinilor**

$$n - m = 1$$

$$\sigma_a = \frac{\sum Re(p_i) - \sum Re(z_i)}{n-m} = \frac{-1 - 0}{1} = -1$$

$$\theta_k = \frac{(2k+1) \cdot 180°}{1}: 180°$$

Centrul asimptotelor: $$\sigma_a = -1$$.

**Pasul 4: Segmente pe axa reală**

$$\text{Singularități reale: } -1$$

Un punct pe axa reală aparține LR dacă la dreapta sa se află un număr impar de poli și zerouri reale.

**Pasul 5: Intersecția cu axa $$j\omega$$**

Se determină prin criteriul Routh-Hurwitz aplicat polinomului caracteristic al buclei închise, identificând valoarea lui $$k$$ pentru care un rând devine zero.

**Concluzie:** Locul rădăcinilor are 1 ramuri, pleacă din 1 poli și ajunge în 0 zerouri + 1 asimptote.


### Analiza în Spațiul Stărilor — G1

> Analiza în spațiul stărilor verifică proprietățile structurale ale sistemului: controlabilitatea (posibilitatea de a duce sistemul în orice stare prin intrare), observabilitatea (posibilitatea de a determina starea din ieșire) și minimalitatea (realizare de ordin minim, echivalentă cu controlabilitate + observabilitate simultane).

**Pasul 1: Matricele spațiului stărilor (Forma Canonică de Control)**

$$A = \left[\begin{matrix}-1\end{matrix}\right]$$

$$B = \left[\begin{matrix}1\end{matrix}\right]$$

$$C = \left[\begin{matrix}1\end{matrix}\right]$$

$$D = \left[\begin{matrix}0\end{matrix}\right]$$

Matricele au fost obținute prin conversia TF → FCC.

**Pasul 2: Verificarea controlabilității**

$$Q_c = [B \quad AB \quad \dots \quad A^{0}B] = \left[\begin{matrix}1\end{matrix}\right]$$

$$\det(Q_c) = 1$$

$$\text{rang}(Q_c) = 1$$

rang($$Q_c$$) = 1 = 1 (ordinul sistemului). Sistemul **este controlabil**.

**Pasul 3: Verificarea observabilității**

$$Q_o = \begin{bmatrix} C \\ CA \\ \vdots \\ CA^{0} \end{bmatrix} = \left[\begin{matrix}1\end{matrix}\right]$$

$$\det(Q_o) = 1$$

$$\text{rang}(Q_o) = 1$$

rang($$Q_o$$) = 1 = 1 (ordinul sistemului). Sistemul **este observabil**.

**Pasul 4: Verificarea minimalității**

Sistemul **este minimal** (controlabil: da, observabil: da).

**Pasul 5: Forma Canonică de Control (FCC)**

$$A_{FCC} = \left[\begin{matrix}-1\end{matrix}\right]$$

$$B_{FCC} = \left[\begin{matrix}1\end{matrix}\right]$$

$$C_{FCC} = \left[\begin{matrix}1\end{matrix}\right]$$

$$D_{FCC} = \left[\begin{matrix}0\end{matrix}\right]$$

**Pasul 6: Forma Canonică de Observare (FCO)**

$$A_{FCO} = A_{FCC}^T = \left[\begin{matrix}-1\end{matrix}\right]$$

$$B_{FCO} = C_{FCC}^T = \left[\begin{matrix}1\end{matrix}\right]$$

$$C_{FCO} = B_{FCC}^T = \left[\begin{matrix}1\end{matrix}\right]$$

$$D_{FCO} = \left[\begin{matrix}0\end{matrix}\right]$$

**Concluzie:** Sistemul de ordin 1 este controlabil și observabil — realizare minimală.


---
## Sistemul `G2`

### Analiza Polilor și Zerourilor — G2

> Polii sunt valorile lui $s$ pentru care numitorul funcției de transfer se anulează. Zerourile sunt valorile lui $s$ pentru care numărătorul se anulează. Polii determină stabilitatea și caracterul răspunsului, iar zerourile influențează amplitudinea componentelor.

**Pasul 1: Funcția de transfer**

$$H(s) = \frac{1}{s + 2}$$

**Pasul 2: Calculul polilor (rădăcinile numitorului)**

$$\text{Denominator: } s + 2 = 0$$

$$p_{1} = -2$$

$$p_{1} = -2$$ — real, stabil (semiplanul stâng)

**Pasul 3: Calculul zerourilor**

Sistemul nu are zerouri finite.

**Pasul 4: Clasificarea stabilității externe (BIBO)**

**Extern stabil** (BIBO stabil) — toți polii în semiplanul stâng.

**Pasul 5: Clasificarea regimului de funcționare**

Regim: **aperiodic amortizat**.

**Concluzie:** Sistemul are 1 pol(i) și 0 zero(uri). **Extern stabil** (BIBO stabil) — toți polii în semiplanul stâng. Regim: **aperiodic amortizat**.


### Analiza Stabilității — G2

> Criteriul Routh-Hurwitz determină numărul de poli cu parte reală pozitivă (instabili) fără a calcula explicit polii. Se construiește un tabel din coeficienții polinomului caracteristic, iar numărul de schimbări de semn pe prima coloană indică numărul de poli instabili.

**Pasul 1: Polinomul caracteristic**

$$P(s) = s + 2$$

Grad: 1. Coeficienți: ['1', '2'].

**Pasul 2: Verificarea condiției necesare**

Condiție necesară îndeplinită: toți coeficienții sunt prezenți și au același semn. Se continuă cu verificarea prin tabelul Routh.

**Pasul 3: Construcția tabelului Routh-Hurwitz**

$$\begin{array}{c|c}
s^{1} & 1 \\
s^{0} & 2 \\
\end{array}$$

**Pasul 4: Interpretarea tabelului**

Nu există schimbări de semn pe prima coloană. **Sistemul este stabil.**

**Concluzie:** Sistemul este **stabil**.


### Răspunsul la Treaptă Unitară — G2

> Răspunsul la treaptă unitară se obține calculând $$Y(s) = H(s) \cdot \frac{1}{s}$$, urmat de descompunerea în fracții parțiale și aplicarea transformatei Laplace inverse. Valoarea finală se poate verifica prin Teorema Valorii Finale: $$y(\infty) = \lim_{s \to 0} s \cdot Y(s)$$.

**Pasul 1: Funcția de transfer**

$$H(s) = \frac{1}{s + 2}$$

**Pasul 2: Calculul $$Y(s)$$ pentru intrare treaptă unitară $$U(s) = 1/s$$**

$$Y(s) = H(s) \cdot U(s) = \frac{1}{s + 2} \cdot \frac{1}{s}$$

$$Y(s) = \frac{1}{s^{2} + 2 s}$$

**Pasul 3: Expresia Y(s) în domeniul Laplace**

$$Y(s) = \frac{1}{s^{2} + 2 s}$$

**Pasul 4: Factorizarea numitorului**

$$Y(s) = \frac{1}{s \left(s + 2\right)}$$

**Pasul 5: Descompunerea în fracții parțiale**

$$Y(s) = - \frac{1}{2 \left(s + 2\right)} + \frac{1}{2 s}$$

**Pasul 6: Termenii descompunerii**

$$\text{Term: } \frac{1}{2 s}$$

$$\text{Term: } - \frac{1}{2 \left(s + 2\right)}$$

**Pasul 7: Transformata Laplace inversă**

$$y(t) = \mathcal{L}^{-1}\{- \frac{1}{2 \left(s + 2\right)} + \frac{1}{2 s}\}$$

$$y(t) = \frac{1}{2} - \frac{e^{- 2 t}}{2}$$

**Pasul 8: Verificare prin Teorema Valorii Finale**

$$y(\infty) = \lim_{s \to 0} s \cdot Y(s) = \lim_{s \to 0} \frac{1}{s + 2} = \frac{1}{2}$$

Valoarea finală a răspunsului la treaptă: $$y(\infty) = \frac{1}{2}$$.

**Concluzie:** Răspunsul la treaptă: $$y(t) = \frac{1}{2} - \frac{e^{- 2 t}}{2}$$


### Răspunsul la Impuls (Funcția Pondere) — G2

> Răspunsul la impuls (funcția pondere) este $$h(t) = \mathcal{L}^{-1}\{H(s)\}$$. Reprezintă răspunsul sistemului la intrarea $$u(t) = \delta(t)$$, adică $$U(s) = 1$$.

**Pasul 1: Funcția de transfer**

$$H(s) = \frac{1}{s + 2}$$

**Pasul 2: $$Y(s) = H(s) \cdot U(s) = H(s) \cdot 1 = H(s)$$**

$$Y(s) = \frac{1}{s + 2}$$

**Pasul 3: Expresia H(s) în domeniul Laplace**

$$H(s) = \frac{1}{s + 2}$$

**Pasul 4: Factorizarea numitorului**

$$H(s) = \frac{1}{s + 2}$$

**Pasul 5: Descompunerea în fracții parțiale**

$$H(s) = \frac{1}{s + 2}$$

**Pasul 6: Transformata Laplace inversă**

$$h(t) = \mathcal{L}^{-1}\{\frac{1}{s + 2}\}$$

$$h(t) = e^{- 2 t}$$

**Concluzie:** Funcția pondere: $$h(t) = e^{- 2 t}$$


### Eroarea Staționară — G2

> Eroarea staționară măsoară diferența dintre referință și ieșire la regim permanent. Se calculează folosind Teorema Valorii Finale: $$e_{st} = \lim_{s \to 0} \frac{s \cdot R(s)}{1 + H_{des}(s)}$$. Tipul sistemului (numărul de integratori) determină capacitatea de urmărire.

**Pasul 1: Identificarea tipului sistemului**

$$H(s) = \frac{1}{s + 2}$$

Sistemul are **0 integrator(i)** (pol(i) în $$s=0$$) → **Sistem de tip 0**.

**Pasul 2: Calculul constantelor de eroare**

$$k_p = \lim_{s \to 0} H(s) = \frac{1}{2}$$

$$k_v = \lim_{s \to 0} s \cdot H(s) = 0$$

$$k_a = \lim_{s \to 0} s^2 \cdot H(s) = 0$$

**Pasul 3: Eroarea staționară la treaptă unitară ($$R(s) = 1/s$$)**

$$e_{st,treapta} = \frac{1}{1 + k_p} = \frac{1}{1 + \frac{1}{2}} = \frac{2}{3}$$

Eroarea la treaptă: $$e_{st} = \frac{2}{3}$$.

**Pasul 4: Eroarea staționară la rampă unitară ($$R(s) = 1/s^2$$)**

$$e_{st,rampa} = \frac{1}{k_v} = \frac{1}{0} = \infty$$

Eroarea la rampă: $$e_{st} = \infty$$.

**Pasul 5: Eroarea staționară la parabolă ($$R(s) = 1/s^3$$)**

$$e_{st,parabola} = \frac{1}{k_a} = \frac{1}{0} = \infty$$

**Pasul 6: Rezumat erori staționare**

| Intrare | Eroare |\n|---------|--------|\n| Treaptă | $$\frac{2}{3}$$ |\n| Rampă | $$\infty$$ |\n| Parabolă | $$\infty$$ |

**Concluzie:** Sistem de **tip 0**: eroare la treaptă = $$\frac{2}{3}$$, eroare la rampă = $$\infty$$, eroare la parabolă = $$\infty$$.


### Performanțe Temporale — G2

> Performanțele temporale caracterizează comportarea sistemului la intrare treaptă: suprareglajul ($$\sigma$$), timpul de vârf ($$t_{max}$$), timpul de stabilizare ($$t_s$$), timpul de creștere ($$t_r$$). Pentru sisteme de ordin II standard, aceste mărimi depind de factorul de amortizare $$\zeta$$ și pulsația naturală $$\omega_n$$.

**Pasul 1: Funcția de transfer**

$$H(s) = \frac{1}{s + 2}$$

Sistem de ordin 1.

**Pasul 2: Identificarea parametrilor de ordin I**

$$H(s) = \frac{k}{\tau s + 1}$$

$$\tau = \frac{1}{2} \text{ s}$$

$$k = \frac{1}{2}$$

**Pasul 3: Performanțe temporale**

$$\text{Static gain: } k = \frac{1}{2}$$

$$\text{Time constant: } \tau = \frac{1}{2} \text{ s}$$

$$\text{Rise time (2%): } t_r = 4\tau = 2 \text{ s}$$

$$\text{Slope at origin: } k/\tau = 1$$

Sistemul atinge 63% din valoarea finală la $$t = \tau = \frac{1}{2}$$ s și se stabilizează (±2%) la $$t_r = 2$$ s.

**Concluzie:** Sistem de ordin I: $$k = \frac{1}{2}$$, $$\tau = \frac{1}{2}$$ s, $$t_r = 2$$ s. Fără suprareglaj.


### Analiza în Frecvență — G2

> Analiza în frecvență studiază comportarea sistemului la intrări sinusoidale. Diagrama Bode reprezintă modulul ($$|H(j\omega)|$$ în dB) și faza ($$\angle H(j\omega)$$) în funcție de pulsație. Marginile de stabilitate (câștig și fază) indică robustețea.

**Pasul 1: Funcția de transfer în frecvență $$H(j\omega)$$**

$$H(s) = \frac{1}{s + 2}$$

$$H(j\omega) = \frac{1}{i \omega + 2}$$

**Pasul 2: Modulul și faza**

$$|H(j\omega)| = \frac{1}{\sqrt{\omega^{2} + 4}}$$

$$\angle H(j\omega) = \arctan\frac{\text{Im}}{\text{Re}} = - \operatorname{atan}{\left(\frac{\omega}{2} \right)}$$

**Pasul 3: Câștiguri limită**

$$|H(j \cdot 0)| = \frac{1}{2}$$

$$|H(j \cdot \infty)| = 0$$

Câștig la frecvență joasă: $$\frac{1}{2}$$ (trece-jos).

**Pasul 4: Frecvențele de frângere**

$$\omega_{p,1} = |-2| = 2 \text{ rad/s (pol)}$$

La fiecare frecvență de frângere, panta diagramei Bode se modifică cu ±20 dB/dec.

**Pasul 5: Marginile de stabilitate**

Marginea de câștig ($$G_m$$) și marginea de fază ($$P_m$$) se determină din diagramele Bode. Valorile exacte sunt calculate numeric și afișate pe grafic.

**Concluzie:** Analiza în frecvență completă. Câștig static: $$\frac{1}{2}$$. Consultați diagramele Bode și Nyquist pentru detalii.


### Locul Rădăcinilor — G2

> Locul rădăcinilor (Root Locus) arată traiectoria polilor sistemului în buclă închisă pe măsură ce câștigul $$k$$ variază de la $$0$$ la $$\infty$$. Regulile de trasare: ramurile pleacă din polii buclei deschise și ajung în zerouri (sau la infinit pe asimptote).

**Pasul 1: Polii și zerourile sistemului în buclă deschisă**

$$\text{Poli } (n=1): p_{1} = -2$$

$$\text{Zerouri } (m=0): \text{nu are}$$

**Pasul 2: Numărul de ramuri**

$$\text{Număr ramuri} = n = 1$$

1 ramuri pleacă din poli; 0 ajung în zerouri, 1 merg la infinit.

**Pasul 3: Asimptotele locului rădăcinilor**

$$n - m = 1$$

$$\sigma_a = \frac{\sum Re(p_i) - \sum Re(z_i)}{n-m} = \frac{-2 - 0}{1} = -2$$

$$\theta_k = \frac{(2k+1) \cdot 180°}{1}: 180°$$

Centrul asimptotelor: $$\sigma_a = -2$$.

**Pasul 4: Segmente pe axa reală**

$$\text{Singularități reale: } -2$$

Un punct pe axa reală aparține LR dacă la dreapta sa se află un număr impar de poli și zerouri reale.

**Pasul 5: Intersecția cu axa $$j\omega$$**

Se determină prin criteriul Routh-Hurwitz aplicat polinomului caracteristic al buclei închise, identificând valoarea lui $$k$$ pentru care un rând devine zero.

**Concluzie:** Locul rădăcinilor are 1 ramuri, pleacă din 1 poli și ajunge în 0 zerouri + 1 asimptote.


### Analiza în Spațiul Stărilor — G2

> Analiza în spațiul stărilor verifică proprietățile structurale ale sistemului: controlabilitatea (posibilitatea de a duce sistemul în orice stare prin intrare), observabilitatea (posibilitatea de a determina starea din ieșire) și minimalitatea (realizare de ordin minim, echivalentă cu controlabilitate + observabilitate simultane).

**Pasul 1: Matricele spațiului stărilor (Forma Canonică de Control)**

$$A = \left[\begin{matrix}-2\end{matrix}\right]$$

$$B = \left[\begin{matrix}1\end{matrix}\right]$$

$$C = \left[\begin{matrix}1\end{matrix}\right]$$

$$D = \left[\begin{matrix}0\end{matrix}\right]$$

Matricele au fost obținute prin conversia TF → FCC.

**Pasul 2: Verificarea controlabilității**

$$Q_c = [B \quad AB \quad \dots \quad A^{0}B] = \left[\begin{matrix}1\end{matrix}\right]$$

$$\det(Q_c) = 1$$

$$\text{rang}(Q_c) = 1$$

rang($$Q_c$$) = 1 = 1 (ordinul sistemului). Sistemul **este controlabil**.

**Pasul 3: Verificarea observabilității**

$$Q_o = \begin{bmatrix} C \\ CA \\ \vdots \\ CA^{0} \end{bmatrix} = \left[\begin{matrix}1\end{matrix}\right]$$

$$\det(Q_o) = 1$$

$$\text{rang}(Q_o) = 1$$

rang($$Q_o$$) = 1 = 1 (ordinul sistemului). Sistemul **este observabil**.

**Pasul 4: Verificarea minimalității**

Sistemul **este minimal** (controlabil: da, observabil: da).

**Pasul 5: Forma Canonică de Control (FCC)**

$$A_{FCC} = \left[\begin{matrix}-2\end{matrix}\right]$$

$$B_{FCC} = \left[\begin{matrix}1\end{matrix}\right]$$

$$C_{FCC} = \left[\begin{matrix}1\end{matrix}\right]$$

$$D_{FCC} = \left[\begin{matrix}0\end{matrix}\right]$$

**Pasul 6: Forma Canonică de Observare (FCO)**

$$A_{FCO} = A_{FCC}^T = \left[\begin{matrix}-2\end{matrix}\right]$$

$$B_{FCO} = C_{FCC}^T = \left[\begin{matrix}1\end{matrix}\right]$$

$$C_{FCO} = B_{FCC}^T = \left[\begin{matrix}1\end{matrix}\right]$$

$$D_{FCO} = \left[\begin{matrix}0\end{matrix}\right]$$

**Concluzie:** Sistemul de ordin 1 este controlabil și observabil — realizare minimală.


---
## Sistemul `H_serie`

### Analiza Polilor și Zerourilor — H_serie

> Polii sunt valorile lui $s$ pentru care numitorul funcției de transfer se anulează. Zerourile sunt valorile lui $s$ pentru care numărătorul se anulează. Polii determină stabilitatea și caracterul răspunsului, iar zerourile influențează amplitudinea componentelor.

**Pasul 1: Funcția de transfer**

$$H(s) = \frac{1}{s^{2} + 3 s + 2}$$

**Pasul 2: Calculul polilor (rădăcinile numitorului)**

$$\text{Denominator: } s^{2} + 3 s + 2 = 0$$

$$p_{1} = -2$$

$$p_{2} = -1$$

$$p_{1} = -2$$ — real, stabil (semiplanul stâng)
$$p_{2} = -1$$ — real, stabil (semiplanul stâng)

**Pasul 3: Calculul zerourilor**

Sistemul nu are zerouri finite.

**Pasul 4: Clasificarea stabilității externe (BIBO)**

**Extern stabil** (BIBO stabil) — toți polii în semiplanul stâng.

**Pasul 5: Clasificarea regimului de funcționare**

Regim: **aperiodic amortizat**.

**Concluzie:** Sistemul are 2 pol(i) și 0 zero(uri). **Extern stabil** (BIBO stabil) — toți polii în semiplanul stâng. Regim: **aperiodic amortizat**.


### Analiza Stabilității — H_serie

> Criteriul Routh-Hurwitz determină numărul de poli cu parte reală pozitivă (instabili) fără a calcula explicit polii. Se construiește un tabel din coeficienții polinomului caracteristic, iar numărul de schimbări de semn pe prima coloană indică numărul de poli instabili.

**Pasul 1: Polinomul caracteristic**

$$P(s) = s^{2} + 3 s + 2$$

Grad: 2. Coeficienți: ['1', '3', '2'].

**Pasul 2: Verificarea condiției necesare**

Condiție necesară îndeplinită: toți coeficienții sunt prezenți și au același semn. Se continuă cu verificarea prin tabelul Routh.

**Pasul 3: Construcția tabelului Routh-Hurwitz**

$$\begin{array}{c|cc}
s^{2} & 1 & 2 \\
s^{1} & 3 & 0 \\
s^{0} & 2 & 0 \\
\end{array}$$

**Pasul 4: Interpretarea tabelului**

Nu există schimbări de semn pe prima coloană. **Sistemul este stabil.**

**Concluzie:** Sistemul este **stabil**.


### Răspunsul la Treaptă Unitară — H_serie

> Răspunsul la treaptă unitară se obține calculând $$Y(s) = H(s) \cdot \frac{1}{s}$$, urmat de descompunerea în fracții parțiale și aplicarea transformatei Laplace inverse. Valoarea finală se poate verifica prin Teorema Valorii Finale: $$y(\infty) = \lim_{s \to 0} s \cdot Y(s)$$.

**Pasul 1: Funcția de transfer**

$$H(s) = \frac{1}{s^{2} + 3 s + 2}$$

**Pasul 2: Calculul $$Y(s)$$ pentru intrare treaptă unitară $$U(s) = 1/s$$**

$$Y(s) = H(s) \cdot U(s) = \frac{1}{s^{2} + 3 s + 2} \cdot \frac{1}{s}$$

$$Y(s) = \frac{1}{s^{3} + 3 s^{2} + 2 s}$$

**Pasul 3: Expresia Y(s) în domeniul Laplace**

$$Y(s) = \frac{1}{s^{3} + 3 s^{2} + 2 s}$$

**Pasul 4: Factorizarea numitorului**

$$Y(s) = \frac{1}{s \left(s + 1\right) \left(s + 2\right)}$$

**Pasul 5: Descompunerea în fracții parțiale**

$$Y(s) = \frac{1}{2 \left(s + 2\right)} - \frac{1}{s + 1} + \frac{1}{2 s}$$

**Pasul 6: Termenii descompunerii**

$$\text{Term: } \frac{1}{2 s}$$

$$\text{Term: } \frac{1}{2 \left(s + 2\right)}$$

$$\text{Term: } - \frac{1}{s + 1}$$

**Pasul 7: Transformata Laplace inversă**

$$y(t) = \mathcal{L}^{-1}\{\frac{1}{2 \left(s + 2\right)} - \frac{1}{s + 1} + \frac{1}{2 s}\}$$

$$y(t) = \frac{1}{2} - e^{- t} + \frac{e^{- 2 t}}{2}$$

**Pasul 8: Verificare prin Teorema Valorii Finale**

$$y(\infty) = \lim_{s \to 0} s \cdot Y(s) = \lim_{s \to 0} \frac{1}{s^{2} + 3 s + 2} = \frac{1}{2}$$

Valoarea finală a răspunsului la treaptă: $$y(\infty) = \frac{1}{2}$$.

**Concluzie:** Răspunsul la treaptă: $$y(t) = \frac{1}{2} - e^{- t} + \frac{e^{- 2 t}}{2}$$


### Răspunsul la Impuls (Funcția Pondere) — H_serie

> Răspunsul la impuls (funcția pondere) este $$h(t) = \mathcal{L}^{-1}\{H(s)\}$$. Reprezintă răspunsul sistemului la intrarea $$u(t) = \delta(t)$$, adică $$U(s) = 1$$.

**Pasul 1: Funcția de transfer**

$$H(s) = \frac{1}{s^{2} + 3 s + 2}$$

**Pasul 2: $$Y(s) = H(s) \cdot U(s) = H(s) \cdot 1 = H(s)$$**

$$Y(s) = \frac{1}{s^{2} + 3 s + 2}$$

**Pasul 3: Expresia H(s) în domeniul Laplace**

$$H(s) = \frac{1}{s^{2} + 3 s + 2}$$

**Pasul 4: Factorizarea numitorului**

$$H(s) = \frac{1}{\left(s + 1\right) \left(s + 2\right)}$$

**Pasul 5: Descompunerea în fracții parțiale**

$$H(s) = - \frac{1}{s + 2} + \frac{1}{s + 1}$$

**Pasul 6: Termenii descompunerii**

$$\text{Term: } \frac{1}{s + 1}$$

$$\text{Term: } - \frac{1}{s + 2}$$

**Pasul 7: Transformata Laplace inversă**

$$h(t) = \mathcal{L}^{-1}\{- \frac{1}{s + 2} + \frac{1}{s + 1}\}$$

$$h(t) = \left(e^{t} - 1\right) e^{- 2 t}$$

**Concluzie:** Funcția pondere: $$h(t) = \left(e^{t} - 1\right) e^{- 2 t}$$


### Eroarea Staționară — H_serie

> Eroarea staționară măsoară diferența dintre referință și ieșire la regim permanent. Se calculează folosind Teorema Valorii Finale: $$e_{st} = \lim_{s \to 0} \frac{s \cdot R(s)}{1 + H_{des}(s)}$$. Tipul sistemului (numărul de integratori) determină capacitatea de urmărire.

**Pasul 1: Identificarea tipului sistemului**

$$H(s) = \frac{1}{s^{2} + 3 s + 2}$$

Sistemul are **0 integrator(i)** (pol(i) în $$s=0$$) → **Sistem de tip 0**.

**Pasul 2: Calculul constantelor de eroare**

$$k_p = \lim_{s \to 0} H(s) = \frac{1}{2}$$

$$k_v = \lim_{s \to 0} s \cdot H(s) = 0$$

$$k_a = \lim_{s \to 0} s^2 \cdot H(s) = 0$$

**Pasul 3: Eroarea staționară la treaptă unitară ($$R(s) = 1/s$$)**

$$e_{st,treapta} = \frac{1}{1 + k_p} = \frac{1}{1 + \frac{1}{2}} = \frac{2}{3}$$

Eroarea la treaptă: $$e_{st} = \frac{2}{3}$$.

**Pasul 4: Eroarea staționară la rampă unitară ($$R(s) = 1/s^2$$)**

$$e_{st,rampa} = \frac{1}{k_v} = \frac{1}{0} = \infty$$

Eroarea la rampă: $$e_{st} = \infty$$.

**Pasul 5: Eroarea staționară la parabolă ($$R(s) = 1/s^3$$)**

$$e_{st,parabola} = \frac{1}{k_a} = \frac{1}{0} = \infty$$

**Pasul 6: Rezumat erori staționare**

| Intrare | Eroare |\n|---------|--------|\n| Treaptă | $$\frac{2}{3}$$ |\n| Rampă | $$\infty$$ |\n| Parabolă | $$\infty$$ |

**Concluzie:** Sistem de **tip 0**: eroare la treaptă = $$\frac{2}{3}$$, eroare la rampă = $$\infty$$, eroare la parabolă = $$\infty$$.


### Performanțe Temporale — H_serie

> Performanțele temporale caracterizează comportarea sistemului la intrare treaptă: suprareglajul ($$\sigma$$), timpul de vârf ($$t_{max}$$), timpul de stabilizare ($$t_s$$), timpul de creștere ($$t_r$$). Pentru sisteme de ordin II standard, aceste mărimi depind de factorul de amortizare $$\zeta$$ și pulsația naturală $$\omega_n$$.

**Pasul 1: Funcția de transfer**

$$H(s) = \frac{1}{s^{2} + 3 s + 2}$$

Sistem de ordin 2.

**Pasul 2: Comparare cu forma standard $$s^2 + 2\zeta\omega_n s + \omega_n^2$$**

$$\omega_n^2 = 2 \Rightarrow \omega_n = \sqrt{2} \text{ rad/s}$$

$$2\zeta\omega_n = 3 \Rightarrow \zeta = \frac{3 \sqrt{2}}{4}$$

$$k = \frac{1}{2}$$

**Pasul 3: Clasificarea regimului**

$$\zeta = \frac{3 \sqrt{2}}{4}$$

Regim: **supraamortizat (2 poli reali distincți)**.

**Concluzie:** Sistem de ordin II (supraamortizat (2 poli reali distincți)): $$\zeta = \frac{3 \sqrt{2}}{4}$$, $$\omega_n = \sqrt{2}$$ rad/s.


### Analiza în Frecvență — H_serie

> Analiza în frecvență studiază comportarea sistemului la intrări sinusoidale. Diagrama Bode reprezintă modulul ($$|H(j\omega)|$$ în dB) și faza ($$\angle H(j\omega)$$) în funcție de pulsație. Marginile de stabilitate (câștig și fază) indică robustețea.

**Pasul 1: Funcția de transfer în frecvență $$H(j\omega)$$**

$$H(s) = \frac{1}{s^{2} + 3 s + 2}$$

$$H(j\omega) = \frac{1}{- \omega^{2} + 3 i \omega + 2}$$

**Pasul 2: Modulul și faza**

$$|H(j\omega)| = \frac{1}{\sqrt{\omega^{4} + 5 \omega^{2} + 4}}$$

$$\angle H(j\omega) = \arctan\frac{\text{Im}}{\text{Re}} = \operatorname{atan}_{2}{\left(- \frac{3 \omega}{\omega^{4} + 5 \omega^{2} + 4},\frac{2 - \omega^{2}}{\omega^{4} + 5 \omega^{2} + 4} \right)}$$

**Pasul 3: Câștiguri limită**

$$|H(j \cdot 0)| = \frac{1}{2}$$

$$|H(j \cdot \infty)| = 0$$

Câștig la frecvență joasă: $$\frac{1}{2}$$ (trece-jos).

**Pasul 4: Frecvențele de frângere**

$$\omega_{p,1} = |-2| = 2 \text{ rad/s (pol)}$$

$$\omega_{p,2} = |-1| = 1 \text{ rad/s (pol)}$$

La fiecare frecvență de frângere, panta diagramei Bode se modifică cu ±20 dB/dec.

**Pasul 5: Marginile de stabilitate**

Marginea de câștig ($$G_m$$) și marginea de fază ($$P_m$$) se determină din diagramele Bode. Valorile exacte sunt calculate numeric și afișate pe grafic.

**Concluzie:** Analiza în frecvență completă. Câștig static: $$\frac{1}{2}$$. Consultați diagramele Bode și Nyquist pentru detalii.


### Locul Rădăcinilor — H_serie

> Locul rădăcinilor (Root Locus) arată traiectoria polilor sistemului în buclă închisă pe măsură ce câștigul $$k$$ variază de la $$0$$ la $$\infty$$. Regulile de trasare: ramurile pleacă din polii buclei deschise și ajung în zerouri (sau la infinit pe asimptote).

**Pasul 1: Polii și zerourile sistemului în buclă deschisă**

$$\text{Poli } (n=2): p_{1} = -2, p_{2} = -1$$

$$\text{Zerouri } (m=0): \text{nu are}$$

**Pasul 2: Numărul de ramuri**

$$\text{Număr ramuri} = n = 2$$

2 ramuri pleacă din poli; 0 ajung în zerouri, 2 merg la infinit.

**Pasul 3: Asimptotele locului rădăcinilor**

$$n - m = 2$$

$$\sigma_a = \frac{\sum Re(p_i) - \sum Re(z_i)}{n-m} = \frac{-3 - 0}{2} = - \frac{3}{2}$$

$$\theta_k = \frac{(2k+1) \cdot 180°}{2}: 90°, 270°$$

Centrul asimptotelor: $$\sigma_a = - \frac{3}{2}$$.

**Pasul 4: Segmente pe axa reală**

$$\text{Singularități reale: } -1, -2$$

Un punct pe axa reală aparține LR dacă la dreapta sa se află un număr impar de poli și zerouri reale.

**Pasul 5: Punctele de desprindere (breakaway/break-in)**

$$\frac{d}{ds}\left(\frac{-P(s)}{Z(s)}\right) = 0$$

$$\text{Soluții: } - \frac{3}{2}$$

Puncte reale candidate: - \frac{3}{2}. Se verifică dacă aparțin segmentelor LR de pe axa reală.

**Pasul 6: Intersecția cu axa $$j\omega$$**

Se determină prin criteriul Routh-Hurwitz aplicat polinomului caracteristic al buclei închise, identificând valoarea lui $$k$$ pentru care un rând devine zero.

**Concluzie:** Locul rădăcinilor are 2 ramuri, pleacă din 2 poli și ajunge în 0 zerouri + 2 asimptote.


### Analiza în Spațiul Stărilor — H_serie

> Analiza în spațiul stărilor verifică proprietățile structurale ale sistemului: controlabilitatea (posibilitatea de a duce sistemul în orice stare prin intrare), observabilitatea (posibilitatea de a determina starea din ieșire) și minimalitatea (realizare de ordin minim, echivalentă cu controlabilitate + observabilitate simultane).

**Pasul 1: Matricele spațiului stărilor (Forma Canonică de Control)**

$$A = \left[\begin{matrix}0 & 1\\-2 & -3\end{matrix}\right]$$

$$B = \left[\begin{matrix}0\\1\end{matrix}\right]$$

$$C = \left[\begin{matrix}1 & 0\end{matrix}\right]$$

$$D = \left[\begin{matrix}0\end{matrix}\right]$$

Matricele au fost obținute prin conversia TF → FCC.

**Pasul 2: Verificarea controlabilității**

$$Q_c = [B \quad AB \quad \dots \quad A^{1}B] = \left[\begin{matrix}0 & 1\\1 & -3\end{matrix}\right]$$

$$\det(Q_c) = -1$$

$$\text{rang}(Q_c) = 2$$

rang($$Q_c$$) = 2 = 2 (ordinul sistemului). Sistemul **este controlabil**.

**Pasul 3: Verificarea observabilității**

$$Q_o = \begin{bmatrix} C \\ CA \\ \vdots \\ CA^{1} \end{bmatrix} = \left[\begin{matrix}1 & 0\\0 & 1\end{matrix}\right]$$

$$\det(Q_o) = 1$$

$$\text{rang}(Q_o) = 2$$

rang($$Q_o$$) = 2 = 2 (ordinul sistemului). Sistemul **este observabil**.

**Pasul 4: Verificarea minimalității**

Sistemul **este minimal** (controlabil: da, observabil: da).

**Pasul 5: Forma Canonică de Control (FCC)**

$$A_{FCC} = \left[\begin{matrix}0 & 1\\-2 & -3\end{matrix}\right]$$

$$B_{FCC} = \left[\begin{matrix}0\\1\end{matrix}\right]$$

$$C_{FCC} = \left[\begin{matrix}1 & 0\end{matrix}\right]$$

$$D_{FCC} = \left[\begin{matrix}0\end{matrix}\right]$$

**Pasul 6: Forma Canonică de Observare (FCO)**

$$A_{FCO} = A_{FCC}^T = \left[\begin{matrix}0 & -2\\1 & -3\end{matrix}\right]$$

$$B_{FCO} = C_{FCC}^T = \left[\begin{matrix}1\\0\end{matrix}\right]$$

$$C_{FCO} = B_{FCC}^T = \left[\begin{matrix}0 & 1\end{matrix}\right]$$

$$D_{FCO} = \left[\begin{matrix}0\end{matrix}\right]$$

**Concluzie:** Sistemul de ordin 2 este controlabil și observabil — realizare minimală.


---
## Sistemul `H_fb`

### Analiza Polilor și Zerourilor — H_fb

> Polii sunt valorile lui $s$ pentru care numitorul funcției de transfer se anulează. Zerourile sunt valorile lui $s$ pentru care numărătorul se anulează. Polii determină stabilitatea și caracterul răspunsului, iar zerourile influențează amplitudinea componentelor.

**Pasul 1: Funcția de transfer**

$$H(s) = \frac{1}{s^{2} + 3 s + 3}$$

**Pasul 2: Calculul polilor (rădăcinile numitorului)**

$$\text{Denominator: } s^{2} + 3 s + 3 = 0$$

$$p_{1} = - \frac{3}{2} - \frac{\sqrt{3} i}{2}$$

$$p_{2} = - \frac{3}{2} + \frac{\sqrt{3} i}{2}$$

$$p_{1} = - \frac{3}{2} - \frac{\sqrt{3} i}{2}$$ — complex, stabil (semiplanul stâng)
$$p_{2} = - \frac{3}{2} + \frac{\sqrt{3} i}{2}$$ — complex, stabil (semiplanul stâng)

**Pasul 3: Calculul zerourilor**

Sistemul nu are zerouri finite.

**Pasul 4: Clasificarea stabilității externe (BIBO)**

**Extern stabil** (BIBO stabil) — toți polii în semiplanul stâng.

**Pasul 5: Clasificarea regimului de funcționare**

Regim: **oscilant amortizat**.

**Concluzie:** Sistemul are 2 pol(i) și 0 zero(uri). **Extern stabil** (BIBO stabil) — toți polii în semiplanul stâng. Regim: **oscilant amortizat**.


### Analiza Stabilității — H_fb

> Criteriul Routh-Hurwitz determină numărul de poli cu parte reală pozitivă (instabili) fără a calcula explicit polii. Se construiește un tabel din coeficienții polinomului caracteristic, iar numărul de schimbări de semn pe prima coloană indică numărul de poli instabili.

**Pasul 1: Polinomul caracteristic**

$$P(s) = s^{2} + 3 s + 3$$

Grad: 2. Coeficienți: ['1', '3', '3'].

**Pasul 2: Verificarea condiției necesare**

Condiție necesară îndeplinită: toți coeficienții sunt prezenți și au același semn. Se continuă cu verificarea prin tabelul Routh.

**Pasul 3: Construcția tabelului Routh-Hurwitz**

$$\begin{array}{c|cc}
s^{2} & 1 & 3 \\
s^{1} & 3 & 0 \\
s^{0} & 3 & 0 \\
\end{array}$$

**Pasul 4: Interpretarea tabelului**

Nu există schimbări de semn pe prima coloană. **Sistemul este stabil.**

**Concluzie:** Sistemul este **stabil**.


### Răspunsul la Treaptă Unitară — H_fb

> Răspunsul la treaptă unitară se obține calculând $$Y(s) = H(s) \cdot \frac{1}{s}$$, urmat de descompunerea în fracții parțiale și aplicarea transformatei Laplace inverse. Valoarea finală se poate verifica prin Teorema Valorii Finale: $$y(\infty) = \lim_{s \to 0} s \cdot Y(s)$$.

**Pasul 1: Funcția de transfer**

$$H(s) = \frac{1}{s^{2} + 3 s + 3}$$

**Pasul 2: Calculul $$Y(s)$$ pentru intrare treaptă unitară $$U(s) = 1/s$$**

$$Y(s) = H(s) \cdot U(s) = \frac{1}{s^{2} + 3 s + 3} \cdot \frac{1}{s}$$

$$Y(s) = \frac{1}{s^{3} + 3 s^{2} + 3 s}$$

**Pasul 3: Expresia Y(s) în domeniul Laplace**

$$Y(s) = \frac{1}{s^{3} + 3 s^{2} + 3 s}$$

**Pasul 4: Factorizarea numitorului**

$$Y(s) = \frac{1}{s \left(s^{2} + 3 s + 3\right)}$$

**Pasul 5: Descompunerea în fracții parțiale**

$$Y(s) = - \frac{s + 3}{3 \left(s^{2} + 3 s + 3\right)} + \frac{1}{3 s}$$

**Pasul 6: Termenii descompunerii**

$$\text{Term: } \frac{1}{3 s}$$

$$\text{Term: } - \frac{s + 3}{3 \left(s^{2} + 3 s + 3\right)}$$

**Pasul 7: Transformata Laplace inversă**

$$y(t) = \mathcal{L}^{-1}\{- \frac{s + 3}{3 \left(s^{2} + 3 s + 3\right)} + \frac{1}{3 s}\}$$

$$y(t) = \frac{1}{3} - \frac{2 e^{- \frac{3 t}{2}} \sin{\left(\frac{\sqrt{3} t}{2} + \frac{\pi}{6} \right)}}{3}$$

**Pasul 8: Verificare prin Teorema Valorii Finale**

$$y(\infty) = \lim_{s \to 0} s \cdot Y(s) = \lim_{s \to 0} \frac{1}{s^{2} + 3 s + 3} = \frac{1}{3}$$

Valoarea finală a răspunsului la treaptă: $$y(\infty) = \frac{1}{3}$$.

**Concluzie:** Răspunsul la treaptă: $$y(t) = \frac{1}{3} - \frac{2 e^{- \frac{3 t}{2}} \sin{\left(\frac{\sqrt{3} t}{2} + \frac{\pi}{6} \right)}}{3}$$


### Răspunsul la Impuls (Funcția Pondere) — H_fb

> Răspunsul la impuls (funcția pondere) este $$h(t) = \mathcal{L}^{-1}\{H(s)\}$$. Reprezintă răspunsul sistemului la intrarea $$u(t) = \delta(t)$$, adică $$U(s) = 1$$.

**Pasul 1: Funcția de transfer**

$$H(s) = \frac{1}{s^{2} + 3 s + 3}$$

**Pasul 2: $$Y(s) = H(s) \cdot U(s) = H(s) \cdot 1 = H(s)$$**

$$Y(s) = \frac{1}{s^{2} + 3 s + 3}$$

**Pasul 3: Expresia H(s) în domeniul Laplace**

$$H(s) = \frac{1}{s^{2} + 3 s + 3}$$

**Pasul 4: Factorizarea numitorului**

$$H(s) = \frac{1}{s^{2} + 3 s + 3}$$

**Pasul 5: Descompunerea în fracții parțiale**

$$H(s) = \frac{1}{s^{2} + 3 s + 3}$$

**Pasul 6: Transformata Laplace inversă**

$$h(t) = \mathcal{L}^{-1}\{\frac{1}{s^{2} + 3 s + 3}\}$$

$$h(t) = \frac{2 \sqrt{3} e^{- \frac{3 t}{2}} \sin{\left(\frac{\sqrt{3} t}{2} \right)}}{3}$$

**Concluzie:** Funcția pondere: $$h(t) = \frac{2 \sqrt{3} e^{- \frac{3 t}{2}} \sin{\left(\frac{\sqrt{3} t}{2} \right)}}{3}$$


### Eroarea Staționară — H_fb

> Eroarea staționară măsoară diferența dintre referință și ieșire la regim permanent. Se calculează folosind Teorema Valorii Finale: $$e_{st} = \lim_{s \to 0} \frac{s \cdot R(s)}{1 + H_{des}(s)}$$. Tipul sistemului (numărul de integratori) determină capacitatea de urmărire.

**Pasul 1: Identificarea tipului sistemului**

$$H(s) = \frac{1}{s^{2} + 3 s + 3}$$

Sistemul are **0 integrator(i)** (pol(i) în $$s=0$$) → **Sistem de tip 0**.

**Pasul 2: Calculul constantelor de eroare**

$$k_p = \lim_{s \to 0} H(s) = \frac{1}{3}$$

$$k_v = \lim_{s \to 0} s \cdot H(s) = 0$$

$$k_a = \lim_{s \to 0} s^2 \cdot H(s) = 0$$

**Pasul 3: Eroarea staționară la treaptă unitară ($$R(s) = 1/s$$)**

$$e_{st,treapta} = \frac{1}{1 + k_p} = \frac{1}{1 + \frac{1}{3}} = \frac{3}{4}$$

Eroarea la treaptă: $$e_{st} = \frac{3}{4}$$.

**Pasul 4: Eroarea staționară la rampă unitară ($$R(s) = 1/s^2$$)**

$$e_{st,rampa} = \frac{1}{k_v} = \frac{1}{0} = \infty$$

Eroarea la rampă: $$e_{st} = \infty$$.

**Pasul 5: Eroarea staționară la parabolă ($$R(s) = 1/s^3$$)**

$$e_{st,parabola} = \frac{1}{k_a} = \frac{1}{0} = \infty$$

**Pasul 6: Rezumat erori staționare**

| Intrare | Eroare |\n|---------|--------|\n| Treaptă | $$\frac{3}{4}$$ |\n| Rampă | $$\infty$$ |\n| Parabolă | $$\infty$$ |

**Concluzie:** Sistem de **tip 0**: eroare la treaptă = $$\frac{3}{4}$$, eroare la rampă = $$\infty$$, eroare la parabolă = $$\infty$$.


### Performanțe Temporale — H_fb

> Performanțele temporale caracterizează comportarea sistemului la intrare treaptă: suprareglajul ($$\sigma$$), timpul de vârf ($$t_{max}$$), timpul de stabilizare ($$t_s$$), timpul de creștere ($$t_r$$). Pentru sisteme de ordin II standard, aceste mărimi depind de factorul de amortizare $$\zeta$$ și pulsația naturală $$\omega_n$$.

**Pasul 1: Funcția de transfer**

$$H(s) = \frac{1}{s^{2} + 3 s + 3}$$

Sistem de ordin 2.

**Pasul 2: Comparare cu forma standard $$s^2 + 2\zeta\omega_n s + \omega_n^2$$**

$$\omega_n^2 = 3 \Rightarrow \omega_n = \sqrt{3} \text{ rad/s}$$

$$2\zeta\omega_n = 3 \Rightarrow \zeta = \frac{\sqrt{3}}{2}$$

$$k = \frac{1}{3}$$

**Pasul 3: Clasificarea regimului**

$$\zeta = \frac{\sqrt{3}}{2}$$

Regim: **subamortizat / oscilant amortizat (poli complex conjugați)**.

**Pasul 4: Performanțe temporale (sistem subamortizat)**

$$\omega_d = \omega_n\sqrt{1-\zeta^2} = \frac{\sqrt{3}}{2} \text{ rad/s}$$

$$\sigma = e^{-\pi\zeta/\sqrt{1-\zeta^2}} = e^{- \sqrt{3} \pi} \approx 0.4333\%$$

$$t_{max} = \frac{\pi}{\omega_d} = \frac{2 \sqrt{3} \pi}{3} \text{ s}$$

$$t_s \approx \frac{4}{\zeta\omega_n} = \frac{8}{3} \text{ s}$$

**Concluzie:** Sistem de ordin II subamortizat: $$\zeta = \frac{\sqrt{3}}{2}$$, $$\omega_n = \sqrt{3}$$ rad/s, suprareglaj $$\sigma = 0.4333\%$$, $$t_s \approx \frac{8}{3}$$ s.


### Analiza în Frecvență — H_fb

> Analiza în frecvență studiază comportarea sistemului la intrări sinusoidale. Diagrama Bode reprezintă modulul ($$|H(j\omega)|$$ în dB) și faza ($$\angle H(j\omega)$$) în funcție de pulsație. Marginile de stabilitate (câștig și fază) indică robustețea.

**Pasul 1: Funcția de transfer în frecvență $$H(j\omega)$$**

$$H(s) = \frac{1}{s^{2} + 3 s + 3}$$

$$H(j\omega) = \frac{1}{- \omega^{2} + 3 i \omega + 3}$$

**Pasul 2: Modulul și faza**

$$|H(j\omega)| = \frac{1}{\sqrt{\omega^{4} + 3 \omega^{2} + 9}}$$

$$\angle H(j\omega) = \arctan\frac{\text{Im}}{\text{Re}} = \operatorname{atan}_{2}{\left(- \frac{3 \omega}{\omega^{4} + 3 \omega^{2} + 9},\frac{3 - \omega^{2}}{\omega^{4} + 3 \omega^{2} + 9} \right)}$$

**Pasul 3: Câștiguri limită**

$$|H(j \cdot 0)| = \frac{1}{3}$$

$$|H(j \cdot \infty)| = 0$$

Câștig la frecvență joasă: $$\frac{1}{3}$$ (trece-jos).

**Pasul 4: Marginile de stabilitate**

Marginea de câștig ($$G_m$$) și marginea de fază ($$P_m$$) se determină din diagramele Bode. Valorile exacte sunt calculate numeric și afișate pe grafic.

**Concluzie:** Analiza în frecvență completă. Câștig static: $$\frac{1}{3}$$. Consultați diagramele Bode și Nyquist pentru detalii.


### Locul Rădăcinilor — H_fb

> Locul rădăcinilor (Root Locus) arată traiectoria polilor sistemului în buclă închisă pe măsură ce câștigul $$k$$ variază de la $$0$$ la $$\infty$$. Regulile de trasare: ramurile pleacă din polii buclei deschise și ajung în zerouri (sau la infinit pe asimptote).

**Pasul 1: Polii și zerourile sistemului în buclă deschisă**

$$\text{Poli } (n=2): p_{1} = - \frac{3}{2} - \frac{\sqrt{3} i}{2}, p_{2} = - \frac{3}{2} + \frac{\sqrt{3} i}{2}$$

$$\text{Zerouri } (m=0): \text{nu are}$$

**Pasul 2: Numărul de ramuri**

$$\text{Număr ramuri} = n = 2$$

2 ramuri pleacă din poli; 0 ajung în zerouri, 2 merg la infinit.

**Pasul 3: Asimptotele locului rădăcinilor**

$$n - m = 2$$

$$\sigma_a = \frac{\sum Re(p_i) - \sum Re(z_i)}{n-m} = \frac{-3 - 0}{2} = - \frac{3}{2}$$

$$\theta_k = \frac{(2k+1) \cdot 180°}{2}: 90°, 270°$$

Centrul asimptotelor: $$\sigma_a = - \frac{3}{2}$$.

**Pasul 4: Punctele de desprindere (breakaway/break-in)**

$$\frac{d}{ds}\left(\frac{-P(s)}{Z(s)}\right) = 0$$

$$\text{Soluții: } - \frac{3}{2}$$

Puncte reale candidate: - \frac{3}{2}. Se verifică dacă aparțin segmentelor LR de pe axa reală.

**Pasul 5: Intersecția cu axa $$j\omega$$**

Se determină prin criteriul Routh-Hurwitz aplicat polinomului caracteristic al buclei închise, identificând valoarea lui $$k$$ pentru care un rând devine zero.

**Concluzie:** Locul rădăcinilor are 2 ramuri, pleacă din 2 poli și ajunge în 0 zerouri + 2 asimptote.


### Analiza în Spațiul Stărilor — H_fb

> Analiza în spațiul stărilor verifică proprietățile structurale ale sistemului: controlabilitatea (posibilitatea de a duce sistemul în orice stare prin intrare), observabilitatea (posibilitatea de a determina starea din ieșire) și minimalitatea (realizare de ordin minim, echivalentă cu controlabilitate + observabilitate simultane).

**Pasul 1: Matricele spațiului stărilor (Forma Canonică de Control)**

$$A = \left[\begin{matrix}0 & 1\\-3 & -3\end{matrix}\right]$$

$$B = \left[\begin{matrix}0\\1\end{matrix}\right]$$

$$C = \left[\begin{matrix}1 & 0\end{matrix}\right]$$

$$D = \left[\begin{matrix}0\end{matrix}\right]$$

Matricele au fost obținute prin conversia TF → FCC.

**Pasul 2: Verificarea controlabilității**

$$Q_c = [B \quad AB \quad \dots \quad A^{1}B] = \left[\begin{matrix}0 & 1\\1 & -3\end{matrix}\right]$$

$$\det(Q_c) = -1$$

$$\text{rang}(Q_c) = 2$$

rang($$Q_c$$) = 2 = 2 (ordinul sistemului). Sistemul **este controlabil**.

**Pasul 3: Verificarea observabilității**

$$Q_o = \begin{bmatrix} C \\ CA \\ \vdots \\ CA^{1} \end{bmatrix} = \left[\begin{matrix}1 & 0\\0 & 1\end{matrix}\right]$$

$$\det(Q_o) = 1$$

$$\text{rang}(Q_o) = 2$$

rang($$Q_o$$) = 2 = 2 (ordinul sistemului). Sistemul **este observabil**.

**Pasul 4: Verificarea minimalității**

Sistemul **este minimal** (controlabil: da, observabil: da).

**Pasul 5: Forma Canonică de Control (FCC)**

$$A_{FCC} = \left[\begin{matrix}0 & 1\\-3 & -3\end{matrix}\right]$$

$$B_{FCC} = \left[\begin{matrix}0\\1\end{matrix}\right]$$

$$C_{FCC} = \left[\begin{matrix}1 & 0\end{matrix}\right]$$

$$D_{FCC} = \left[\begin{matrix}0\end{matrix}\right]$$

**Pasul 6: Forma Canonică de Observare (FCO)**

$$A_{FCO} = A_{FCC}^T = \left[\begin{matrix}0 & -3\\1 & -3\end{matrix}\right]$$

$$B_{FCO} = C_{FCC}^T = \left[\begin{matrix}1\\0\end{matrix}\right]$$

$$C_{FCO} = B_{FCC}^T = \left[\begin{matrix}0 & 1\end{matrix}\right]$$

$$D_{FCO} = \left[\begin{matrix}0\end{matrix}\right]$$

**Concluzie:** Sistemul de ordin 2 este controlabil și observabil — realizare minimală.


---
## Sistemul `Handrei`

### Analiza Polilor și Zerourilor — Handrei

> Polii sunt valorile lui $s$ pentru care numitorul funcției de transfer se anulează. Zerourile sunt valorile lui $s$ pentru care numărătorul se anulează. Polii determină stabilitatea și caracterul răspunsului, iar zerourile influențează amplitudinea componentelor.

**Pasul 1: Funcția de transfer**

$$H(s) = \frac{2}{s + 2}$$

**Pasul 2: Calculul polilor (rădăcinile numitorului)**

$$\text{Denominator: } s + 2 = 0$$

$$p_{1} = -2$$

$$p_{1} = -2$$ — real, stabil (semiplanul stâng)

**Pasul 3: Calculul zerourilor**

Sistemul nu are zerouri finite.

**Pasul 4: Clasificarea stabilității externe (BIBO)**

**Extern stabil** (BIBO stabil) — toți polii în semiplanul stâng.

**Pasul 5: Clasificarea regimului de funcționare**

Regim: **aperiodic amortizat**.

**Concluzie:** Sistemul are 1 pol(i) și 0 zero(uri). **Extern stabil** (BIBO stabil) — toți polii în semiplanul stâng. Regim: **aperiodic amortizat**.


### Analiza Stabilității — Handrei

> Criteriul Routh-Hurwitz determină numărul de poli cu parte reală pozitivă (instabili) fără a calcula explicit polii. Se construiește un tabel din coeficienții polinomului caracteristic, iar numărul de schimbări de semn pe prima coloană indică numărul de poli instabili.

**Pasul 1: Polinomul caracteristic**

$$P(s) = s + 2$$

Grad: 1. Coeficienți: ['1', '2'].

**Pasul 2: Verificarea condiției necesare**

Condiție necesară îndeplinită: toți coeficienții sunt prezenți și au același semn. Se continuă cu verificarea prin tabelul Routh.

**Pasul 3: Construcția tabelului Routh-Hurwitz**

$$\begin{array}{c|c}
s^{1} & 1 \\
s^{0} & 2 \\
\end{array}$$

**Pasul 4: Interpretarea tabelului**

Nu există schimbări de semn pe prima coloană. **Sistemul este stabil.**

**Concluzie:** Sistemul este **stabil**.


### Răspunsul la Treaptă Unitară — Handrei

> Răspunsul la treaptă unitară se obține calculând $$Y(s) = H(s) \cdot \frac{1}{s}$$, urmat de descompunerea în fracții parțiale și aplicarea transformatei Laplace inverse. Valoarea finală se poate verifica prin Teorema Valorii Finale: $$y(\infty) = \lim_{s \to 0} s \cdot Y(s)$$.

**Pasul 1: Funcția de transfer**

$$H(s) = \frac{2}{s + 2}$$

**Pasul 2: Calculul $$Y(s)$$ pentru intrare treaptă unitară $$U(s) = 1/s$$**

$$Y(s) = H(s) \cdot U(s) = \frac{2}{s + 2} \cdot \frac{1}{s}$$

$$Y(s) = \frac{2}{s^{2} + 2 s}$$

**Pasul 3: Expresia Y(s) în domeniul Laplace**

$$Y(s) = \frac{2}{s^{2} + 2 s}$$

**Pasul 4: Factorizarea numitorului**

$$Y(s) = \frac{2}{s \left(s + 2\right)}$$

**Pasul 5: Descompunerea în fracții parțiale**

$$Y(s) = - \frac{1}{s + 2} + \frac{1}{s}$$

**Pasul 6: Termenii descompunerii**

$$\text{Term: } \frac{1}{s}$$

$$\text{Term: } - \frac{1}{s + 2}$$

**Pasul 7: Transformata Laplace inversă**

$$y(t) = \mathcal{L}^{-1}\{- \frac{1}{s + 2} + \frac{1}{s}\}$$

$$y(t) = 1 - e^{- 2 t}$$

**Pasul 8: Verificare prin Teorema Valorii Finale**

$$y(\infty) = \lim_{s \to 0} s \cdot Y(s) = \lim_{s \to 0} \frac{2}{s + 2} = 1$$

Valoarea finală a răspunsului la treaptă: $$y(\infty) = 1$$.

**Concluzie:** Răspunsul la treaptă: $$y(t) = 1 - e^{- 2 t}$$


### Răspunsul la Impuls (Funcția Pondere) — Handrei

> Răspunsul la impuls (funcția pondere) este $$h(t) = \mathcal{L}^{-1}\{H(s)\}$$. Reprezintă răspunsul sistemului la intrarea $$u(t) = \delta(t)$$, adică $$U(s) = 1$$.

**Pasul 1: Funcția de transfer**

$$H(s) = \frac{2}{s + 2}$$

**Pasul 2: $$Y(s) = H(s) \cdot U(s) = H(s) \cdot 1 = H(s)$$**

$$Y(s) = \frac{2}{s + 2}$$

**Pasul 3: Expresia H(s) în domeniul Laplace**

$$H(s) = \frac{2}{s + 2}$$

**Pasul 4: Factorizarea numitorului**

$$H(s) = \frac{2}{s + 2}$$

**Pasul 5: Descompunerea în fracții parțiale**

$$H(s) = \frac{2}{s + 2}$$

**Pasul 6: Transformata Laplace inversă**

$$h(t) = \mathcal{L}^{-1}\{\frac{2}{s + 2}\}$$

$$h(t) = 2 e^{- 2 t}$$

**Concluzie:** Funcția pondere: $$h(t) = 2 e^{- 2 t}$$


### Eroarea Staționară — Handrei

> Eroarea staționară măsoară diferența dintre referință și ieșire la regim permanent. Se calculează folosind Teorema Valorii Finale: $$e_{st} = \lim_{s \to 0} \frac{s \cdot R(s)}{1 + H_{des}(s)}$$. Tipul sistemului (numărul de integratori) determină capacitatea de urmărire.

**Pasul 1: Identificarea tipului sistemului**

$$H(s) = \frac{2}{s + 2}$$

Sistemul are **0 integrator(i)** (pol(i) în $$s=0$$) → **Sistem de tip 0**.

**Pasul 2: Calculul constantelor de eroare**

$$k_p = \lim_{s \to 0} H(s) = 1$$

$$k_v = \lim_{s \to 0} s \cdot H(s) = 0$$

$$k_a = \lim_{s \to 0} s^2 \cdot H(s) = 0$$

**Pasul 3: Eroarea staționară la treaptă unitară ($$R(s) = 1/s$$)**

$$e_{st,treapta} = \frac{1}{1 + k_p} = \frac{1}{1 + 1} = \frac{1}{2}$$

Eroarea la treaptă: $$e_{st} = \frac{1}{2}$$.

**Pasul 4: Eroarea staționară la rampă unitară ($$R(s) = 1/s^2$$)**

$$e_{st,rampa} = \frac{1}{k_v} = \frac{1}{0} = \infty$$

Eroarea la rampă: $$e_{st} = \infty$$.

**Pasul 5: Eroarea staționară la parabolă ($$R(s) = 1/s^3$$)**

$$e_{st,parabola} = \frac{1}{k_a} = \frac{1}{0} = \infty$$

**Pasul 6: Rezumat erori staționare**

| Intrare | Eroare |\n|---------|--------|\n| Treaptă | $$\frac{1}{2}$$ |\n| Rampă | $$\infty$$ |\n| Parabolă | $$\infty$$ |

**Concluzie:** Sistem de **tip 0**: eroare la treaptă = $$\frac{1}{2}$$, eroare la rampă = $$\infty$$, eroare la parabolă = $$\infty$$.


### Performanțe Temporale — Handrei

> Performanțele temporale caracterizează comportarea sistemului la intrare treaptă: suprareglajul ($$\sigma$$), timpul de vârf ($$t_{max}$$), timpul de stabilizare ($$t_s$$), timpul de creștere ($$t_r$$). Pentru sisteme de ordin II standard, aceste mărimi depind de factorul de amortizare $$\zeta$$ și pulsația naturală $$\omega_n$$.

**Pasul 1: Funcția de transfer**

$$H(s) = \frac{2}{s + 2}$$

Sistem de ordin 1.

**Pasul 2: Identificarea parametrilor de ordin I**

$$H(s) = \frac{k}{\tau s + 1}$$

$$\tau = \frac{1}{2} \text{ s}$$

$$k = 1$$

**Pasul 3: Performanțe temporale**

$$\text{Static gain: } k = 1$$

$$\text{Time constant: } \tau = \frac{1}{2} \text{ s}$$

$$\text{Rise time (2%): } t_r = 4\tau = 2 \text{ s}$$

$$\text{Slope at origin: } k/\tau = 2$$

Sistemul atinge 63% din valoarea finală la $$t = \tau = \frac{1}{2}$$ s și se stabilizează (±2%) la $$t_r = 2$$ s.

**Concluzie:** Sistem de ordin I: $$k = 1$$, $$\tau = \frac{1}{2}$$ s, $$t_r = 2$$ s. Fără suprareglaj.


### Analiza în Frecvență — Handrei

> Analiza în frecvență studiază comportarea sistemului la intrări sinusoidale. Diagrama Bode reprezintă modulul ($$|H(j\omega)|$$ în dB) și faza ($$\angle H(j\omega)$$) în funcție de pulsație. Marginile de stabilitate (câștig și fază) indică robustețea.

**Pasul 1: Funcția de transfer în frecvență $$H(j\omega)$$**

$$H(s) = \frac{2}{s + 2}$$

$$H(j\omega) = \frac{2}{i \omega + 2}$$

**Pasul 2: Modulul și faza**

$$|H(j\omega)| = \frac{2}{\sqrt{\omega^{2} + 4}}$$

$$\angle H(j\omega) = \arctan\frac{\text{Im}}{\text{Re}} = - \operatorname{atan}{\left(\frac{\omega}{2} \right)}$$

**Pasul 3: Câștiguri limită**

$$|H(j \cdot 0)| = 1$$

$$|H(j \cdot \infty)| = 0$$

Câștig la frecvență joasă: $$1$$ (trece-jos).

**Pasul 4: Frecvențele de frângere**

$$\omega_{p,1} = |-2| = 2 \text{ rad/s (pol)}$$

La fiecare frecvență de frângere, panta diagramei Bode se modifică cu ±20 dB/dec.

**Pasul 5: Marginile de stabilitate**

Marginea de câștig ($$G_m$$) și marginea de fază ($$P_m$$) se determină din diagramele Bode. Valorile exacte sunt calculate numeric și afișate pe grafic.

**Concluzie:** Analiza în frecvență completă. Câștig static: $$1$$. Consultați diagramele Bode și Nyquist pentru detalii.


### Locul Rădăcinilor — Handrei

> Locul rădăcinilor (Root Locus) arată traiectoria polilor sistemului în buclă închisă pe măsură ce câștigul $$k$$ variază de la $$0$$ la $$\infty$$. Regulile de trasare: ramurile pleacă din polii buclei deschise și ajung în zerouri (sau la infinit pe asimptote).

**Pasul 1: Polii și zerourile sistemului în buclă deschisă**

$$\text{Poli } (n=1): p_{1} = -2$$

$$\text{Zerouri } (m=0): \text{nu are}$$

**Pasul 2: Numărul de ramuri**

$$\text{Număr ramuri} = n = 1$$

1 ramuri pleacă din poli; 0 ajung în zerouri, 1 merg la infinit.

**Pasul 3: Asimptotele locului rădăcinilor**

$$n - m = 1$$

$$\sigma_a = \frac{\sum Re(p_i) - \sum Re(z_i)}{n-m} = \frac{-2 - 0}{1} = -2$$

$$\theta_k = \frac{(2k+1) \cdot 180°}{1}: 180°$$

Centrul asimptotelor: $$\sigma_a = -2$$.

**Pasul 4: Segmente pe axa reală**

$$\text{Singularități reale: } -2$$

Un punct pe axa reală aparține LR dacă la dreapta sa se află un număr impar de poli și zerouri reale.

**Pasul 5: Intersecția cu axa $$j\omega$$**

Se determină prin criteriul Routh-Hurwitz aplicat polinomului caracteristic al buclei închise, identificând valoarea lui $$k$$ pentru care un rând devine zero.

**Concluzie:** Locul rădăcinilor are 1 ramuri, pleacă din 1 poli și ajunge în 0 zerouri + 1 asimptote.


### Analiza în Spațiul Stărilor — Handrei

> Analiza în spațiul stărilor verifică proprietățile structurale ale sistemului: controlabilitatea (posibilitatea de a duce sistemul în orice stare prin intrare), observabilitatea (posibilitatea de a determina starea din ieșire) și minimalitatea (realizare de ordin minim, echivalentă cu controlabilitate + observabilitate simultane).

**Pasul 1: Matricele spațiului stărilor (Forma Canonică de Control)**

$$A = \left[\begin{matrix}-2\end{matrix}\right]$$

$$B = \left[\begin{matrix}1\end{matrix}\right]$$

$$C = \left[\begin{matrix}2\end{matrix}\right]$$

$$D = \left[\begin{matrix}0\end{matrix}\right]$$

Matricele au fost obținute prin conversia TF → FCC.

**Pasul 2: Verificarea controlabilității**

$$Q_c = [B \quad AB \quad \dots \quad A^{0}B] = \left[\begin{matrix}1\end{matrix}\right]$$

$$\det(Q_c) = 1$$

$$\text{rang}(Q_c) = 1$$

rang($$Q_c$$) = 1 = 1 (ordinul sistemului). Sistemul **este controlabil**.

**Pasul 3: Verificarea observabilității**

$$Q_o = \begin{bmatrix} C \\ CA \\ \vdots \\ CA^{0} \end{bmatrix} = \left[\begin{matrix}2\end{matrix}\right]$$

$$\det(Q_o) = 2$$

$$\text{rang}(Q_o) = 1$$

rang($$Q_o$$) = 1 = 1 (ordinul sistemului). Sistemul **este observabil**.

**Pasul 4: Verificarea minimalității**

Sistemul **este minimal** (controlabil: da, observabil: da).

**Pasul 5: Forma Canonică de Control (FCC)**

$$A_{FCC} = \left[\begin{matrix}-2\end{matrix}\right]$$

$$B_{FCC} = \left[\begin{matrix}1\end{matrix}\right]$$

$$C_{FCC} = \left[\begin{matrix}2\end{matrix}\right]$$

$$D_{FCC} = \left[\begin{matrix}0\end{matrix}\right]$$

**Pasul 6: Forma Canonică de Observare (FCO)**

$$A_{FCO} = A_{FCC}^T = \left[\begin{matrix}-2\end{matrix}\right]$$

$$B_{FCO} = C_{FCC}^T = \left[\begin{matrix}2\end{matrix}\right]$$

$$C_{FCO} = B_{FCC}^T = \left[\begin{matrix}1\end{matrix}\right]$$

$$D_{FCO} = \left[\begin{matrix}0\end{matrix}\right]$$

**Concluzie:** Sistemul de ordin 1 este controlabil și observabil — realizare minimală.


# Verificări și observații

### H1

- **Analiza Polilor și Zerourilor — H1:** Sistemul are 2 pol(i) și 1 zero(uri). **Extern stabil** (BIBO stabil) — toți polii în semiplanul stâng. Regim: **aperiodic amortizat**.
- **Analiza Stabilității — H1:** Sistemul este **stabil**.
- **Răspunsul la Treaptă Unitară — H1:** Răspunsul la treaptă: $$y(t) = \frac{\left(e^{3 t} + 9 e^{t} - 10\right) e^{- 3 t}}{6}$$
- **Răspunsul la Impuls (Funcția Pondere) — H1:** Funcția pondere: $$h(t) = \left(5 - 3 e^{t}\right) e^{- 3 t}$$
- **Eroarea Staționară — H1:** Sistem de **tip 0**: eroare la treaptă = $$\frac{6}{7}$$, eroare la rampă = $$\infty$$, eroare la parabolă = $$\infty$$.
- **Performanțe Temporale — H1:** Sistem de ordin II (supraamortizat (2 poli reali distincți)): $$\zeta = \frac{5 \sqrt{6}}{12}$$, $$\omega_n = \sqrt{6}$$ rad/s.
- **Analiza în Frecvență — H1:** Analiza în frecvență completă. Câștig static: $$\frac{1}{6}$$. Consultați diagramele Bode și Nyquist pentru detalii.
- **Locul Rădăcinilor — H1:** Locul rădăcinilor are 2 ramuri, pleacă din 2 poli și ajunge în 1 zerouri + 1 asimptote.
- **Analiza în Spațiul Stărilor — H1:** Sistemul de ordin 2 este controlabil și observabil — realizare minimală.

### H2

- **Analiza Polilor și Zerourilor — H2:** Sistemul are 2 pol(i) și 0 zero(uri). **Extern stabil** (BIBO stabil) — toți polii în semiplanul stâng. Regim: **oscilant amortizat**.
- **Analiza Stabilității — H2:** Sistemul este **stabil**.
- **Răspunsul la Treaptă Unitară — H2:** Răspunsul la treaptă: $$y(t) = \left(e^{2 t} - \frac{2 \sqrt{21} \sin{\left(\sqrt{21} t \right)}}{21} - \cos{\left(\sqrt{21} t \right)}\right) e^{- 2 t}$$
- **Răspunsul la Impuls (Funcția Pondere) — H2:** Funcția pondere: $$h(t) = \frac{25 \sqrt{21} e^{- 2 t} \sin{\left(\sqrt{21} t \right)}}{21}$$
- **Eroarea Staționară — H2:** Sistem de **tip 0**: eroare la treaptă = $$\frac{1}{2}$$, eroare la rampă = $$\infty$$, eroare la parabolă = $$\infty$$.
- **Performanțe Temporale — H2:** Sistem de ordin II subamortizat: $$\zeta = \frac{2}{5}$$, $$\omega_n = 5$$ rad/s, suprareglaj $$\sigma = 25.38\%$$, $$t_s \approx 2$$ s.
- **Analiza în Frecvență — H2:** Analiza în frecvență completă. Câștig static: $$1$$. Consultați diagramele Bode și Nyquist pentru detalii.
- **Locul Rădăcinilor — H2:** Locul rădăcinilor are 2 ramuri, pleacă din 2 poli și ajunge în 0 zerouri + 2 asimptote.
- **Analiza în Spațiul Stărilor — H2:** Sistemul de ordin 2 este controlabil și observabil — realizare minimală.

### Hdes

- **Analiza Polilor și Zerourilor — Hdes:** Sistemul are 3 pol(i) și 1 zero(uri). **Extern stabil** (BIBO stabil) — toți polii în semiplanul stâng. Regim: **aperiodic amortizat**.
- **Analiza Stabilității — Hdes:** Sistemul este **stabil**.
- **Răspunsul la Treaptă Unitară — Hdes:** Răspunsul la treaptă: $$y(t) = \frac{2}{15} - \frac{3 e^{- t}}{8} + \frac{5 e^{- 3 t}}{12} - \frac{7 e^{- 5 t}}{40}$$
- **Răspunsul la Impuls (Funcția Pondere) — Hdes:** Funcția pondere: $$h(t) = \frac{\left(3 e^{4 t} - 10 e^{2 t} + 7\right) e^{- 5 t}}{8}$$
- **Eroarea Staționară — Hdes:** Sistem de **tip 0**: eroare la treaptă = $$\frac{15}{17}$$, eroare la rampă = $$\infty$$, eroare la parabolă = $$\infty$$.
- **Performanțe Temporale — Hdes:** Sistem de ordin 3. Polul dominant: $$-1$$. Timp de stabilizare estimat: $$\approx 4$$ s.
- **Analiza în Frecvență — Hdes:** Analiza în frecvență completă. Câștig static: $$\frac{2}{15}$$. Consultați diagramele Bode și Nyquist pentru detalii.
- **Locul Rădăcinilor — Hdes:** Locul rădăcinilor are 3 ramuri, pleacă din 3 poli și ajunge în 1 zerouri + 2 asimptote.
- **Analiza în Spațiul Stărilor — Hdes:** Sistemul de ordin 3 este controlabil și observabil — realizare minimală.

### H4

- **Analiza Polilor și Zerourilor — H4:** Sistemul are 3 pol(i) și 0 zero(uri). **Extern stabil** (BIBO stabil) — toți polii în semiplanul stâng. Regim: **aperiodic amortizat**.
- **Analiza Stabilității — H4:** Sistemul este **stabil**.
- **Răspunsul la Treaptă Unitară — H4:** Răspunsul la treaptă: $$y(t) = \frac{\left(e^{3 t} - 3 e^{2 t} + 3 e^{t} - 1\right) e^{- 3 t}}{6}$$
- **Răspunsul la Impuls (Funcția Pondere) — H4:** Funcția pondere: $$h(t) = \frac{\left(e^{2 t} - 2 e^{t} + 1\right) e^{- 3 t}}{2}$$
- **Eroarea Staționară — H4:** Sistem de **tip 0**: eroare la treaptă = $$\frac{6}{7}$$, eroare la rampă = $$\infty$$, eroare la parabolă = $$\infty$$.
- **Performanțe Temporale — H4:** Sistem de ordin 3. Polul dominant: $$-1$$. Timp de stabilizare estimat: $$\approx 4$$ s.
- **Analiza în Frecvență — H4:** Analiza în frecvență completă. Câștig static: $$\frac{1}{6}$$. Consultați diagramele Bode și Nyquist pentru detalii.
- **Locul Rădăcinilor — H4:** Locul rădăcinilor are 3 ramuri, pleacă din 3 poli și ajunge în 0 zerouri + 3 asimptote.
- **Analiza în Spațiul Stărilor — H4:** Sistemul de ordin 3 este controlabil și observabil — realizare minimală.

### sys_ss

- **Analiza Polilor și Zerourilor — sys_ss:** Sistemul are 2 pol(i) și 0 zero(uri). **Extern stabil** (BIBO stabil) — toți polii în semiplanul stâng. Regim: **aperiodic amortizat**.
- **Analiza Stabilității — sys_ss:** Sistemul este **stabil**.
- **Răspunsul la Treaptă Unitară — sys_ss:** Răspunsul la treaptă: $$y(t) = 0.5 + 0.5 e^{- 2.0 t} - 1.0 e^{- 1.0 t}$$
- **Răspunsul la Impuls (Funcția Pondere) — sys_ss:** Funcția pondere: $$h(t) = - 1.0 e^{- 2.0 t} + 1.0 e^{- 1.0 t}$$
- **Eroarea Staționară — sys_ss:** Sistem de **tip 0**: eroare la treaptă = $$\frac{2}{3}$$, eroare la rampă = $$\infty$$, eroare la parabolă = $$\infty$$.
- **Performanțe Temporale — sys_ss:** Sistem de ordin II (supraamortizat (2 poli reali distincți)): $$\zeta = 1.06066017177982$$, $$\omega_n = 1.4142135623731$$ rad/s.
- **Analiza în Frecvență — sys_ss:** Analiza în frecvență completă. Câștig static: $$\frac{1}{2}$$. Consultați diagramele Bode și Nyquist pentru detalii.
- **Locul Rădăcinilor — sys_ss:** Locul rădăcinilor are 2 ramuri, pleacă din 2 poli și ajunge în 0 zerouri + 2 asimptote.
- **Analiza în Spațiul Stărilor — sys_ss:** Sistemul de ordin 2 este controlabil și observabil — realizare minimală.

### H_zpk

- **Analiza Polilor și Zerourilor — H_zpk:** Sistemul are 3 pol(i) și 1 zero(uri). **La limita stabilității externe** — 1 pol(i) pe axa imaginară. Regim: **aperiodic amortizat + integrator (pol în origine)**.
- **Analiza Stabilității — H_zpk:** Sistemul este **stabil**.
- **Răspunsul la Treaptă Unitară — H_zpk:** Răspunsul la treaptă: $$y(t) = \frac{10 t}{3} - \frac{25}{9} + \frac{5 e^{- t}}{2} + \frac{5 e^{- 3 t}}{18}$$
- **Răspunsul la Impuls (Funcția Pondere) — H_zpk:** Funcția pondere: $$h(t) = \frac{10}{3} - \frac{5 e^{- t}}{2} - \frac{5 e^{- 3 t}}{6}$$
- **Eroarea Staționară — H_zpk:** Sistem de **tip 1**: eroare la treaptă = $$0$$, eroare la rampă = $$\frac{3}{10}$$, eroare la parabolă = $$\infty$$.
- **Performanțe Temporale — H_zpk:** Sistem de ordin 3. Polul dominant: $$-1$$. Timp de stabilizare estimat: $$\approx 4$$ s.
- **Analiza în Frecvență — H_zpk:** Analiza în frecvență completă. Câștig static: $$\infty$$. Consultați diagramele Bode și Nyquist pentru detalii.
- **Locul Rădăcinilor — H_zpk:** Locul rădăcinilor are 3 ramuri, pleacă din 3 poli și ajunge în 1 zerouri + 2 asimptote.
- **Analiza în Spațiul Stărilor — H_zpk:** Sistemul de ordin 3 este controlabil și observabil — realizare minimală.

### G1

- **Analiza Polilor și Zerourilor — G1:** Sistemul are 1 pol(i) și 0 zero(uri). **Extern stabil** (BIBO stabil) — toți polii în semiplanul stâng. Regim: **aperiodic amortizat**.
- **Analiza Stabilității — G1:** Sistemul este **stabil**.
- **Răspunsul la Treaptă Unitară — G1:** Răspunsul la treaptă: $$y(t) = 1 - e^{- t}$$
- **Răspunsul la Impuls (Funcția Pondere) — G1:** Funcția pondere: $$h(t) = e^{- t}$$
- **Eroarea Staționară — G1:** Sistem de **tip 0**: eroare la treaptă = $$\frac{1}{2}$$, eroare la rampă = $$\infty$$, eroare la parabolă = $$\infty$$.
- **Performanțe Temporale — G1:** Sistem de ordin I: $$k = 1$$, $$\tau = 1$$ s, $$t_r = 4$$ s. Fără suprareglaj.
- **Analiza în Frecvență — G1:** Analiza în frecvență completă. Câștig static: $$1$$. Consultați diagramele Bode și Nyquist pentru detalii.
- **Locul Rădăcinilor — G1:** Locul rădăcinilor are 1 ramuri, pleacă din 1 poli și ajunge în 0 zerouri + 1 asimptote.
- **Analiza în Spațiul Stărilor — G1:** Sistemul de ordin 1 este controlabil și observabil — realizare minimală.

### G2

- **Analiza Polilor și Zerourilor — G2:** Sistemul are 1 pol(i) și 0 zero(uri). **Extern stabil** (BIBO stabil) — toți polii în semiplanul stâng. Regim: **aperiodic amortizat**.
- **Analiza Stabilității — G2:** Sistemul este **stabil**.
- **Răspunsul la Treaptă Unitară — G2:** Răspunsul la treaptă: $$y(t) = \frac{1}{2} - \frac{e^{- 2 t}}{2}$$
- **Răspunsul la Impuls (Funcția Pondere) — G2:** Funcția pondere: $$h(t) = e^{- 2 t}$$
- **Eroarea Staționară — G2:** Sistem de **tip 0**: eroare la treaptă = $$\frac{2}{3}$$, eroare la rampă = $$\infty$$, eroare la parabolă = $$\infty$$.
- **Performanțe Temporale — G2:** Sistem de ordin I: $$k = \frac{1}{2}$$, $$\tau = \frac{1}{2}$$ s, $$t_r = 2$$ s. Fără suprareglaj.
- **Analiza în Frecvență — G2:** Analiza în frecvență completă. Câștig static: $$\frac{1}{2}$$. Consultați diagramele Bode și Nyquist pentru detalii.
- **Locul Rădăcinilor — G2:** Locul rădăcinilor are 1 ramuri, pleacă din 1 poli și ajunge în 0 zerouri + 1 asimptote.
- **Analiza în Spațiul Stărilor — G2:** Sistemul de ordin 1 este controlabil și observabil — realizare minimală.

### H_serie

- **Analiza Polilor și Zerourilor — H_serie:** Sistemul are 2 pol(i) și 0 zero(uri). **Extern stabil** (BIBO stabil) — toți polii în semiplanul stâng. Regim: **aperiodic amortizat**.
- **Analiza Stabilității — H_serie:** Sistemul este **stabil**.
- **Răspunsul la Treaptă Unitară — H_serie:** Răspunsul la treaptă: $$y(t) = \frac{1}{2} - e^{- t} + \frac{e^{- 2 t}}{2}$$
- **Răspunsul la Impuls (Funcția Pondere) — H_serie:** Funcția pondere: $$h(t) = \left(e^{t} - 1\right) e^{- 2 t}$$
- **Eroarea Staționară — H_serie:** Sistem de **tip 0**: eroare la treaptă = $$\frac{2}{3}$$, eroare la rampă = $$\infty$$, eroare la parabolă = $$\infty$$.
- **Performanțe Temporale — H_serie:** Sistem de ordin II (supraamortizat (2 poli reali distincți)): $$\zeta = \frac{3 \sqrt{2}}{4}$$, $$\omega_n = \sqrt{2}$$ rad/s.
- **Analiza în Frecvență — H_serie:** Analiza în frecvență completă. Câștig static: $$\frac{1}{2}$$. Consultați diagramele Bode și Nyquist pentru detalii.
- **Locul Rădăcinilor — H_serie:** Locul rădăcinilor are 2 ramuri, pleacă din 2 poli și ajunge în 0 zerouri + 2 asimptote.
- **Analiza în Spațiul Stărilor — H_serie:** Sistemul de ordin 2 este controlabil și observabil — realizare minimală.

### H_fb

- **Analiza Polilor și Zerourilor — H_fb:** Sistemul are 2 pol(i) și 0 zero(uri). **Extern stabil** (BIBO stabil) — toți polii în semiplanul stâng. Regim: **oscilant amortizat**.
- **Analiza Stabilității — H_fb:** Sistemul este **stabil**.
- **Răspunsul la Treaptă Unitară — H_fb:** Răspunsul la treaptă: $$y(t) = \frac{1}{3} - \frac{2 e^{- \frac{3 t}{2}} \sin{\left(\frac{\sqrt{3} t}{2} + \frac{\pi}{6} \right)}}{3}$$
- **Răspunsul la Impuls (Funcția Pondere) — H_fb:** Funcția pondere: $$h(t) = \frac{2 \sqrt{3} e^{- \frac{3 t}{2}} \sin{\left(\frac{\sqrt{3} t}{2} \right)}}{3}$$
- **Eroarea Staționară — H_fb:** Sistem de **tip 0**: eroare la treaptă = $$\frac{3}{4}$$, eroare la rampă = $$\infty$$, eroare la parabolă = $$\infty$$.
- **Performanțe Temporale — H_fb:** Sistem de ordin II subamortizat: $$\zeta = \frac{\sqrt{3}}{2}$$, $$\omega_n = \sqrt{3}$$ rad/s, suprareglaj $$\sigma = 0.4333\%$$, $$t_s \approx \frac{8}{3}$$ s.
- **Analiza în Frecvență — H_fb:** Analiza în frecvență completă. Câștig static: $$\frac{1}{3}$$. Consultați diagramele Bode și Nyquist pentru detalii.
- **Locul Rădăcinilor — H_fb:** Locul rădăcinilor are 2 ramuri, pleacă din 2 poli și ajunge în 0 zerouri + 2 asimptote.
- **Analiza în Spațiul Stărilor — H_fb:** Sistemul de ordin 2 este controlabil și observabil — realizare minimală.

### Handrei

- **Analiza Polilor și Zerourilor — Handrei:** Sistemul are 1 pol(i) și 0 zero(uri). **Extern stabil** (BIBO stabil) — toți polii în semiplanul stâng. Regim: **aperiodic amortizat**.
- **Analiza Stabilității — Handrei:** Sistemul este **stabil**.
- **Răspunsul la Treaptă Unitară — Handrei:** Răspunsul la treaptă: $$y(t) = 1 - e^{- 2 t}$$
- **Răspunsul la Impuls (Funcția Pondere) — Handrei:** Funcția pondere: $$h(t) = 2 e^{- 2 t}$$
- **Eroarea Staționară — Handrei:** Sistem de **tip 0**: eroare la treaptă = $$\frac{1}{2}$$, eroare la rampă = $$\infty$$, eroare la parabolă = $$\infty$$.
- **Performanțe Temporale — Handrei:** Sistem de ordin I: $$k = 1$$, $$\tau = \frac{1}{2}$$ s, $$t_r = 2$$ s. Fără suprareglaj.
- **Analiza în Frecvență — Handrei:** Analiza în frecvență completă. Câștig static: $$1$$. Consultați diagramele Bode și Nyquist pentru detalii.
- **Locul Rădăcinilor — Handrei:** Locul rădăcinilor are 1 ramuri, pleacă din 1 poli și ajunge în 0 zerouri + 1 asimptote.
- **Analiza în Spațiul Stărilor — Handrei:** Sistemul de ordin 1 este controlabil și observabil — realizare minimală.

# Grafice

### Grafice — H1

#### Harta Poli-Zerouri
![Harta Poli-Zerouri — H1](pzmap_H1.png)

#### Răspunsul la Treaptă
![Răspunsul la Treaptă — H1](step_H1.png)

#### Răspunsul la Impuls
![Răspunsul la Impuls — H1](impulse_H1.png)

#### Diagrama Bode
![Diagrama Bode — H1](bode_H1.png)

#### Diagrama Nyquist
![Diagrama Nyquist — H1](nyquist_H1.png)

#### Locul Rădăcinilor
![Locul Rădăcinilor — H1](rlocus_H1.png)

### Grafice — H2

#### Harta Poli-Zerouri
![Harta Poli-Zerouri — H2](pzmap_H2.png)

#### Răspunsul la Treaptă
![Răspunsul la Treaptă — H2](step_H2.png)

#### Răspunsul la Impuls
![Răspunsul la Impuls — H2](impulse_H2.png)

#### Diagrama Bode
![Diagrama Bode — H2](bode_H2.png)

#### Diagrama Nyquist
![Diagrama Nyquist — H2](nyquist_H2.png)

#### Locul Rădăcinilor
![Locul Rădăcinilor — H2](rlocus_H2.png)

### Grafice — Hdes

#### Harta Poli-Zerouri
![Harta Poli-Zerouri — Hdes](pzmap_Hdes.png)

#### Răspunsul la Treaptă
![Răspunsul la Treaptă — Hdes](step_Hdes.png)

#### Răspunsul la Impuls
![Răspunsul la Impuls — Hdes](impulse_Hdes.png)

#### Diagrama Bode
![Diagrama Bode — Hdes](bode_Hdes.png)

#### Diagrama Nyquist
![Diagrama Nyquist — Hdes](nyquist_Hdes.png)

#### Locul Rădăcinilor
![Locul Rădăcinilor — Hdes](rlocus_Hdes.png)

### Grafice — H4

#### Harta Poli-Zerouri
![Harta Poli-Zerouri — H4](pzmap_H4.png)

#### Răspunsul la Treaptă
![Răspunsul la Treaptă — H4](step_H4.png)

#### Răspunsul la Impuls
![Răspunsul la Impuls — H4](impulse_H4.png)

#### Diagrama Bode
![Diagrama Bode — H4](bode_H4.png)

#### Diagrama Nyquist
![Diagrama Nyquist — H4](nyquist_H4.png)

#### Locul Rădăcinilor
![Locul Rădăcinilor — H4](rlocus_H4.png)

### Grafice — sys_ss

#### Harta Poli-Zerouri
![Harta Poli-Zerouri — sys_ss](pzmap_sys_ss.png)

#### Răspunsul la Treaptă
![Răspunsul la Treaptă — sys_ss](step_sys_ss.png)

#### Răspunsul la Impuls
![Răspunsul la Impuls — sys_ss](impulse_sys_ss.png)

#### Diagrama Bode
![Diagrama Bode — sys_ss](bode_sys_ss.png)

#### Diagrama Nyquist
![Diagrama Nyquist — sys_ss](nyquist_sys_ss.png)

#### Locul Rădăcinilor
![Locul Rădăcinilor — sys_ss](rlocus_sys_ss.png)

### Grafice — H_zpk

#### Harta Poli-Zerouri
![Harta Poli-Zerouri — H_zpk](pzmap_H_zpk.png)

#### Răspunsul la Treaptă
![Răspunsul la Treaptă — H_zpk](step_H_zpk.png)

#### Răspunsul la Impuls
![Răspunsul la Impuls — H_zpk](impulse_H_zpk.png)

#### Diagrama Bode
![Diagrama Bode — H_zpk](bode_H_zpk.png)

#### Diagrama Nyquist
![Diagrama Nyquist — H_zpk](nyquist_H_zpk.png)

#### Locul Rădăcinilor
![Locul Rădăcinilor — H_zpk](rlocus_H_zpk.png)

### Grafice — G1

#### Harta Poli-Zerouri
![Harta Poli-Zerouri — G1](pzmap_G1.png)

#### Răspunsul la Treaptă
![Răspunsul la Treaptă — G1](step_G1.png)

#### Răspunsul la Impuls
![Răspunsul la Impuls — G1](impulse_G1.png)

#### Diagrama Bode
![Diagrama Bode — G1](bode_G1.png)

#### Diagrama Nyquist
![Diagrama Nyquist — G1](nyquist_G1.png)

#### Locul Rădăcinilor
![Locul Rădăcinilor — G1](rlocus_G1.png)

### Grafice — G2

#### Harta Poli-Zerouri
![Harta Poli-Zerouri — G2](pzmap_G2.png)

#### Răspunsul la Treaptă
![Răspunsul la Treaptă — G2](step_G2.png)

#### Răspunsul la Impuls
![Răspunsul la Impuls — G2](impulse_G2.png)

#### Diagrama Bode
![Diagrama Bode — G2](bode_G2.png)

#### Diagrama Nyquist
![Diagrama Nyquist — G2](nyquist_G2.png)

#### Locul Rădăcinilor
![Locul Rădăcinilor — G2](rlocus_G2.png)

### Grafice — H_serie

#### Harta Poli-Zerouri
![Harta Poli-Zerouri — H_serie](pzmap_H_serie.png)

#### Răspunsul la Treaptă
![Răspunsul la Treaptă — H_serie](step_H_serie.png)

#### Răspunsul la Impuls
![Răspunsul la Impuls — H_serie](impulse_H_serie.png)

#### Diagrama Bode
![Diagrama Bode — H_serie](bode_H_serie.png)

#### Diagrama Nyquist
![Diagrama Nyquist — H_serie](nyquist_H_serie.png)

#### Locul Rădăcinilor
![Locul Rădăcinilor — H_serie](rlocus_H_serie.png)

### Grafice — H_fb

#### Harta Poli-Zerouri
![Harta Poli-Zerouri — H_fb](pzmap_H_fb.png)

#### Răspunsul la Treaptă
![Răspunsul la Treaptă — H_fb](step_H_fb.png)

#### Răspunsul la Impuls
![Răspunsul la Impuls — H_fb](impulse_H_fb.png)

#### Diagrama Bode
![Diagrama Bode — H_fb](bode_H_fb.png)

#### Diagrama Nyquist
![Diagrama Nyquist — H_fb](nyquist_H_fb.png)

#### Locul Rădăcinilor
![Locul Rădăcinilor — H_fb](rlocus_H_fb.png)

### Grafice — Handrei

#### Harta Poli-Zerouri
![Harta Poli-Zerouri — Handrei](pzmap_Handrei.png)

#### Răspunsul la Treaptă
![Răspunsul la Treaptă — Handrei](step_Handrei.png)

#### Răspunsul la Impuls
![Răspunsul la Impuls — Handrei](impulse_Handrei.png)

#### Diagrama Bode
![Diagrama Bode — Handrei](bode_Handrei.png)

#### Diagrama Nyquist
![Diagrama Nyquist — Handrei](nyquist_Handrei.png)

#### Locul Rădăcinilor
![Locul Rădăcinilor — Handrei](rlocus_Handrei.png)

# Concluzii

### H1

- Sistemul are 2 pol(i) și 1 zero(uri). **Extern stabil** (BIBO stabil) — toți polii în semiplanul stâng. Regim: **aperiodic amortizat**.
- Sistemul este **stabil**.
- Răspunsul la treaptă: $$y(t) = \frac{\left(e^{3 t} + 9 e^{t} - 10\right) e^{- 3 t}}{6}$$
- Funcția pondere: $$h(t) = \left(5 - 3 e^{t}\right) e^{- 3 t}$$
- Sistem de **tip 0**: eroare la treaptă = $$\frac{6}{7}$$, eroare la rampă = $$\infty$$, eroare la parabolă = $$\infty$$.
- Sistem de ordin II (supraamortizat (2 poli reali distincți)): $$\zeta = \frac{5 \sqrt{6}}{12}$$, $$\omega_n = \sqrt{6}$$ rad/s.
- Analiza în frecvență completă. Câștig static: $$\frac{1}{6}$$. Consultați diagramele Bode și Nyquist pentru detalii.
- Locul rădăcinilor are 2 ramuri, pleacă din 2 poli și ajunge în 1 zerouri + 1 asimptote.
- Sistemul de ordin 2 este controlabil și observabil — realizare minimală.

### H2

- Sistemul are 2 pol(i) și 0 zero(uri). **Extern stabil** (BIBO stabil) — toți polii în semiplanul stâng. Regim: **oscilant amortizat**.
- Sistemul este **stabil**.
- Răspunsul la treaptă: $$y(t) = \left(e^{2 t} - \frac{2 \sqrt{21} \sin{\left(\sqrt{21} t \right)}}{21} - \cos{\left(\sqrt{21} t \right)}\right) e^{- 2 t}$$
- Funcția pondere: $$h(t) = \frac{25 \sqrt{21} e^{- 2 t} \sin{\left(\sqrt{21} t \right)}}{21}$$
- Sistem de **tip 0**: eroare la treaptă = $$\frac{1}{2}$$, eroare la rampă = $$\infty$$, eroare la parabolă = $$\infty$$.
- Sistem de ordin II subamortizat: $$\zeta = \frac{2}{5}$$, $$\omega_n = 5$$ rad/s, suprareglaj $$\sigma = 25.38\%$$, $$t_s \approx 2$$ s.
- Analiza în frecvență completă. Câștig static: $$1$$. Consultați diagramele Bode și Nyquist pentru detalii.
- Locul rădăcinilor are 2 ramuri, pleacă din 2 poli și ajunge în 0 zerouri + 2 asimptote.
- Sistemul de ordin 2 este controlabil și observabil — realizare minimală.

### Hdes

- Sistemul are 3 pol(i) și 1 zero(uri). **Extern stabil** (BIBO stabil) — toți polii în semiplanul stâng. Regim: **aperiodic amortizat**.
- Sistemul este **stabil**.
- Răspunsul la treaptă: $$y(t) = \frac{2}{15} - \frac{3 e^{- t}}{8} + \frac{5 e^{- 3 t}}{12} - \frac{7 e^{- 5 t}}{40}$$
- Funcția pondere: $$h(t) = \frac{\left(3 e^{4 t} - 10 e^{2 t} + 7\right) e^{- 5 t}}{8}$$
- Sistem de **tip 0**: eroare la treaptă = $$\frac{15}{17}$$, eroare la rampă = $$\infty$$, eroare la parabolă = $$\infty$$.
- Sistem de ordin 3. Polul dominant: $$-1$$. Timp de stabilizare estimat: $$\approx 4$$ s.
- Analiza în frecvență completă. Câștig static: $$\frac{2}{15}$$. Consultați diagramele Bode și Nyquist pentru detalii.
- Locul rădăcinilor are 3 ramuri, pleacă din 3 poli și ajunge în 1 zerouri + 2 asimptote.
- Sistemul de ordin 3 este controlabil și observabil — realizare minimală.

### H4

- Sistemul are 3 pol(i) și 0 zero(uri). **Extern stabil** (BIBO stabil) — toți polii în semiplanul stâng. Regim: **aperiodic amortizat**.
- Sistemul este **stabil**.
- Răspunsul la treaptă: $$y(t) = \frac{\left(e^{3 t} - 3 e^{2 t} + 3 e^{t} - 1\right) e^{- 3 t}}{6}$$
- Funcția pondere: $$h(t) = \frac{\left(e^{2 t} - 2 e^{t} + 1\right) e^{- 3 t}}{2}$$
- Sistem de **tip 0**: eroare la treaptă = $$\frac{6}{7}$$, eroare la rampă = $$\infty$$, eroare la parabolă = $$\infty$$.
- Sistem de ordin 3. Polul dominant: $$-1$$. Timp de stabilizare estimat: $$\approx 4$$ s.
- Analiza în frecvență completă. Câștig static: $$\frac{1}{6}$$. Consultați diagramele Bode și Nyquist pentru detalii.
- Locul rădăcinilor are 3 ramuri, pleacă din 3 poli și ajunge în 0 zerouri + 3 asimptote.
- Sistemul de ordin 3 este controlabil și observabil — realizare minimală.

### sys_ss

- Sistemul are 2 pol(i) și 0 zero(uri). **Extern stabil** (BIBO stabil) — toți polii în semiplanul stâng. Regim: **aperiodic amortizat**.
- Sistemul este **stabil**.
- Răspunsul la treaptă: $$y(t) = 0.5 + 0.5 e^{- 2.0 t} - 1.0 e^{- 1.0 t}$$
- Funcția pondere: $$h(t) = - 1.0 e^{- 2.0 t} + 1.0 e^{- 1.0 t}$$
- Sistem de **tip 0**: eroare la treaptă = $$\frac{2}{3}$$, eroare la rampă = $$\infty$$, eroare la parabolă = $$\infty$$.
- Sistem de ordin II (supraamortizat (2 poli reali distincți)): $$\zeta = 1.06066017177982$$, $$\omega_n = 1.4142135623731$$ rad/s.
- Analiza în frecvență completă. Câștig static: $$\frac{1}{2}$$. Consultați diagramele Bode și Nyquist pentru detalii.
- Locul rădăcinilor are 2 ramuri, pleacă din 2 poli și ajunge în 0 zerouri + 2 asimptote.
- Sistemul de ordin 2 este controlabil și observabil — realizare minimală.

### H_zpk

- Sistemul are 3 pol(i) și 1 zero(uri). **La limita stabilității externe** — 1 pol(i) pe axa imaginară. Regim: **aperiodic amortizat + integrator (pol în origine)**.
- Sistemul este **stabil**.
- Răspunsul la treaptă: $$y(t) = \frac{10 t}{3} - \frac{25}{9} + \frac{5 e^{- t}}{2} + \frac{5 e^{- 3 t}}{18}$$
- Funcția pondere: $$h(t) = \frac{10}{3} - \frac{5 e^{- t}}{2} - \frac{5 e^{- 3 t}}{6}$$
- Sistem de **tip 1**: eroare la treaptă = $$0$$, eroare la rampă = $$\frac{3}{10}$$, eroare la parabolă = $$\infty$$.
- Sistem de ordin 3. Polul dominant: $$-1$$. Timp de stabilizare estimat: $$\approx 4$$ s.
- Analiza în frecvență completă. Câștig static: $$\infty$$. Consultați diagramele Bode și Nyquist pentru detalii.
- Locul rădăcinilor are 3 ramuri, pleacă din 3 poli și ajunge în 1 zerouri + 2 asimptote.
- Sistemul de ordin 3 este controlabil și observabil — realizare minimală.

### G1

- Sistemul are 1 pol(i) și 0 zero(uri). **Extern stabil** (BIBO stabil) — toți polii în semiplanul stâng. Regim: **aperiodic amortizat**.
- Sistemul este **stabil**.
- Răspunsul la treaptă: $$y(t) = 1 - e^{- t}$$
- Funcția pondere: $$h(t) = e^{- t}$$
- Sistem de **tip 0**: eroare la treaptă = $$\frac{1}{2}$$, eroare la rampă = $$\infty$$, eroare la parabolă = $$\infty$$.
- Sistem de ordin I: $$k = 1$$, $$\tau = 1$$ s, $$t_r = 4$$ s. Fără suprareglaj.
- Analiza în frecvență completă. Câștig static: $$1$$. Consultați diagramele Bode și Nyquist pentru detalii.
- Locul rădăcinilor are 1 ramuri, pleacă din 1 poli și ajunge în 0 zerouri + 1 asimptote.
- Sistemul de ordin 1 este controlabil și observabil — realizare minimală.

### G2

- Sistemul are 1 pol(i) și 0 zero(uri). **Extern stabil** (BIBO stabil) — toți polii în semiplanul stâng. Regim: **aperiodic amortizat**.
- Sistemul este **stabil**.
- Răspunsul la treaptă: $$y(t) = \frac{1}{2} - \frac{e^{- 2 t}}{2}$$
- Funcția pondere: $$h(t) = e^{- 2 t}$$
- Sistem de **tip 0**: eroare la treaptă = $$\frac{2}{3}$$, eroare la rampă = $$\infty$$, eroare la parabolă = $$\infty$$.
- Sistem de ordin I: $$k = \frac{1}{2}$$, $$\tau = \frac{1}{2}$$ s, $$t_r = 2$$ s. Fără suprareglaj.
- Analiza în frecvență completă. Câștig static: $$\frac{1}{2}$$. Consultați diagramele Bode și Nyquist pentru detalii.
- Locul rădăcinilor are 1 ramuri, pleacă din 1 poli și ajunge în 0 zerouri + 1 asimptote.
- Sistemul de ordin 1 este controlabil și observabil — realizare minimală.

### H_serie

- Sistemul are 2 pol(i) și 0 zero(uri). **Extern stabil** (BIBO stabil) — toți polii în semiplanul stâng. Regim: **aperiodic amortizat**.
- Sistemul este **stabil**.
- Răspunsul la treaptă: $$y(t) = \frac{1}{2} - e^{- t} + \frac{e^{- 2 t}}{2}$$
- Funcția pondere: $$h(t) = \left(e^{t} - 1\right) e^{- 2 t}$$
- Sistem de **tip 0**: eroare la treaptă = $$\frac{2}{3}$$, eroare la rampă = $$\infty$$, eroare la parabolă = $$\infty$$.
- Sistem de ordin II (supraamortizat (2 poli reali distincți)): $$\zeta = \frac{3 \sqrt{2}}{4}$$, $$\omega_n = \sqrt{2}$$ rad/s.
- Analiza în frecvență completă. Câștig static: $$\frac{1}{2}$$. Consultați diagramele Bode și Nyquist pentru detalii.
- Locul rădăcinilor are 2 ramuri, pleacă din 2 poli și ajunge în 0 zerouri + 2 asimptote.
- Sistemul de ordin 2 este controlabil și observabil — realizare minimală.

### H_fb

- Sistemul are 2 pol(i) și 0 zero(uri). **Extern stabil** (BIBO stabil) — toți polii în semiplanul stâng. Regim: **oscilant amortizat**.
- Sistemul este **stabil**.
- Răspunsul la treaptă: $$y(t) = \frac{1}{3} - \frac{2 e^{- \frac{3 t}{2}} \sin{\left(\frac{\sqrt{3} t}{2} + \frac{\pi}{6} \right)}}{3}$$
- Funcția pondere: $$h(t) = \frac{2 \sqrt{3} e^{- \frac{3 t}{2}} \sin{\left(\frac{\sqrt{3} t}{2} \right)}}{3}$$
- Sistem de **tip 0**: eroare la treaptă = $$\frac{3}{4}$$, eroare la rampă = $$\infty$$, eroare la parabolă = $$\infty$$.
- Sistem de ordin II subamortizat: $$\zeta = \frac{\sqrt{3}}{2}$$, $$\omega_n = \sqrt{3}$$ rad/s, suprareglaj $$\sigma = 0.4333\%$$, $$t_s \approx \frac{8}{3}$$ s.
- Analiza în frecvență completă. Câștig static: $$\frac{1}{3}$$. Consultați diagramele Bode și Nyquist pentru detalii.
- Locul rădăcinilor are 2 ramuri, pleacă din 2 poli și ajunge în 0 zerouri + 2 asimptote.
- Sistemul de ordin 2 este controlabil și observabil — realizare minimală.

### Handrei

- Sistemul are 1 pol(i) și 0 zero(uri). **Extern stabil** (BIBO stabil) — toți polii în semiplanul stâng. Regim: **aperiodic amortizat**.
- Sistemul este **stabil**.
- Răspunsul la treaptă: $$y(t) = 1 - e^{- 2 t}$$
- Funcția pondere: $$h(t) = 2 e^{- 2 t}$$
- Sistem de **tip 0**: eroare la treaptă = $$\frac{1}{2}$$, eroare la rampă = $$\infty$$, eroare la parabolă = $$\infty$$.
- Sistem de ordin I: $$k = 1$$, $$\tau = \frac{1}{2}$$ s, $$t_r = 2$$ s. Fără suprareglaj.
- Analiza în frecvență completă. Câștig static: $$1$$. Consultați diagramele Bode și Nyquist pentru detalii.
- Locul rădăcinilor are 1 ramuri, pleacă din 1 poli și ajunge în 0 zerouri + 1 asimptote.
- Sistemul de ordin 1 este controlabil și observabil — realizare minimală.

---
*Raport generat automat de TS_Helper la 2026-06-07 19:26:29.*