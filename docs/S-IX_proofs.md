# S-IX. Proofs

*Proof of Lemma 3:* The first prediction at $k$ uses $\vartheta_k$, $z^c_k$, and $u_k$, so subtracting it from (10) gives $\epsilon_0 = w^e_k$. Subtracting the error rows of (13b) at $k$ and $k+1$ and inserting $\tilde u_{i|k+1}-u_{i+1|k} = K_b\epsilon_i$ yields (22b) with

$$\begin{aligned}
\Delta_i ={}& \textstyle\sum_{j=1}^{3}(\hat\vartheta'_j-\hat\vartheta_j)\big(A_{ee,j}z^e_{i+1|k}+B_{e,j}u_{i+1|k}\\
&+A_{ec,j}z^c_{i+1|k}\big)+A_{ec}(\hat\vartheta')(\tilde z^c_{i|k+1}-z^c_{i+1|k}),
\end{aligned}$$

$\hat\vartheta' := \hat\vartheta_{i|k+1}$, $\hat\vartheta := \hat\vartheta_{i+1|k}$; both carry the same $s_v$, and their continuous parts differ componentwise by at most $\bar\Delta_{\vartheta,j}$, which gives (22c); a model replacement adds at most $\bar b_G$ by (A4). Since $\epsilon_0 = w^e_k\in\mathcal{W}^e = \mathcal{E}_0$ and $A_{\mathrm{cl}}(\vartheta)\epsilon_i\in\mathop{\mathrm{co}}\bigcup_vA_{\mathrm{cl},v}\mathcal{E}_i$ for every $\vartheta\in\Theta$, induction gives $\epsilon_{i+1}\in\mathcal{E}_{i+1}$.

*Proof of Theorem 1:* *Structure.* For $i\ge N_c-1$, $u_{i+1|k} = K_bz^e_{i+1|k}$, so (22a) gives $\tilde u_{i|k+1} = K_b\tilde z^e_{i|k+1}$ as required by (13c); by Lemma 3, $\epsilon_i\in\mathcal{E}_i$.

*Amplitude.* Since $\epsilon_i\in\mathcal{E}_i$, $|K_b\epsilon_i|\le h_{\mathcal{E}_i}(K_b^{\top}) = \sigma_{i+1}-\sigma_i$. For $i\le N_p-2$, (13d) thus gives $|\tilde u_{i|k+1}|\le\bar u_{\mathrm{fb}}-\sigma_{i+1}+\sigma_{i+1}-\sigma_i = \bar u_{\mathrm{fb}}-\sigma_i$. For $i = N_p-1$, $\tilde z^e_{N_p-1|k+1} = z^e_{N_p|k}+\epsilon_{N_p-1}\in(\mathcal{X}_f\ominus\mathcal{C}_{N_p})\oplus\mathcal{E}_{N_p-1}\subseteq\mathcal{X}_f\ominus\mathcal{C}_{N_p-1}$, because $\mathcal{C}_{N_p} = \mathcal{C}_{N_p-1}\oplus\mathcal{E}_{N_p-1}$ and the inclusion of Section II-A applies;  (14b) then gives the bound.

*Slew.* With $\epsilon_{-1} := 0$, $\Delta\tilde u_{i|k+1} = \Delta u_{i+1|k}+K_b(\epsilon_i-\epsilon_{i-1})$, so that (13e) at $k$, together with $|K_b\epsilon_i|\le\sigma_{i+1}-\sigma_i$ and $|K_b\epsilon_{i-1}|\le\sigma_i-\sigma_{i-1}$, gives $|\Delta\tilde u_{i|k+1}|\le\bar\rho-\sigma_i-\sigma_{i-1}$ for $i\le N_p-1$. For $i = N_p$, $\Delta\tilde u_{N_p|k+1} = K_b((A_{\mathrm{cl}}(\vartheta)-I)\tilde z^e_{N_p-1|k+1}+\tilde d)$ with $\tilde d\in\mathcal{D}$, which (14c) bounds at the vertices and, by convexity, for all $\vartheta\in\Theta$.

*Terminal.* $\tilde z^e_{N_p|k+1}$ is a convex combination of vertex successors of a point of $\mathcal{X}_f\ominus\mathcal{C}_{N_p-1}$, each in the convex set $\mathcal{X}_f\ominus\mathcal{C}_{N_p}$ by (14a). This proves i).

*Cost.* Let $J^{\circ}$ be the candidate cost with all $\epsilon_i = 0$. Then $J^{\circ}-V_k = -\|e_k\|^2_{Q_e}-\|\Delta u_{0|k}\|^2_R+\Gamma$, where, for $x := z^e_{N_p|k}$, $\Gamma := \|C_ez_{N_p|k}\|^2_{Q_e}+\|\Delta u_{N_p|k}\|^2_R+\|A_{\mathrm{cl}}x+d^{\circ}\|^2_P-\|x\|^2_P\le\gamma_f$ by (11), $Q_b\succeq C_e^{\top}Q_eC_e$, $\|A_{\mathrm{cl}}x\|_P\le r_f$, and (14c). The deviations change the cost by at most $L_J\sum_ir_i$, and $V_{k+1}$ is the optimum or the candidate cost; hence (23).

*Bound.* If $M_{1}$ is applied, $V_k = J^{\star}_k\le a_2\|e_k\|^2_{Q_e}+c_0$, so (23) gives $V_{k+1}\le(1-1/a_2)V_k+c_0/a_2+\kappa$; iterating and using $\|e_k\|^2_{Q_e}\le V_k$ (stage cost at $i = 0$) yields (24).
