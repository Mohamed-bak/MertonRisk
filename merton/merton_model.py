
import math
import numpy as np

SQRT2PI = math.sqrt(2*math.pi)

def norm_cdf(x: float) -> float:
    return 0.5 * (1.0 + math.erf(x / math.sqrt(2.0)))

def norm_pdf(x: float) -> float:
    return math.exp(-0.5 * x * x) / SQRT2PI

def merton_equity(V: float, sigma: float, D: float, r: float, T: float):
    sqrtT = math.sqrt(T)
    d1 = (math.log(V / D) + (r + 0.5 * sigma**2) * T) / (sigma * sqrtT)
    d2 = d1 - sigma * sqrtT
    E = V * norm_cdf(d1) - D * math.exp(-r * T) * norm_cdf(d2)
    return E, d1, d2

def jacobian(V, sigma, D, r, T, sigma_E):
    sqrtT = math.sqrt(T)
    E, d1, d2 = merton_equity(V, sigma, D, r, T)
    Nd1 = norm_cdf(d1)
    dE_dV = Nd1
    dE_dsigma = V * norm_pdf(d1) * sqrtT
    dd1_dV = 1.0 / (V * sigma * sqrtT)
    df2_dV = sigma_E * dE_dV - (sigma * Nd1 + norm_pdf(d1) / sqrtT)
    a = math.log(V / D) + r * T + 0.5 * sigma**2 * T
    dd1_dsigma = (sigma**2 * T - a) / (sigma**2 * sqrtT)
    df2_dsigma = sigma_E * dE_dsigma - (V * (Nd1 + sigma * norm_pdf(d1) * dd1_dsigma))
    J = np.array([[dE_dV, dE_dsigma],[df2_dV, df2_dsigma]], dtype=float)
    return J

def newton_raphson(E_obs: float, sigma_E: float, D: float, r: float, T: float,
                   V_init: float=None, sigma_init: float=None,
                   tol: float=1e-10, max_iter: int=100, damping: bool=True,
                   use_pseudoinverse_on_fail: bool=True, seed: int=0):
    if V_init is None:
        V_init = max(E_obs + 0.8 * D * math.exp(-r*T), 1e-8)
    if sigma_init is None:
        sigma_init = min(max(sigma_E, 0.05), 1.5)
    V, sigma = V_init, sigma_init
    method = "Newton-Raphson"
    converged = False
    for k in range(max_iter):
        E, d1, d2 = merton_equity(V, sigma, D, r, T)
        Nd1 = norm_cdf(d1)
        f1 = E - E_obs
        f2 = sigma_E * E - Nd1 * sigma * V
        if max(abs(f1), abs(f2)) < tol:
            converged = True
            break
        J = jacobian(V, sigma, D, r, T, sigma_E)
        F = np.array([f1, f2], dtype=float)
        try:
            det = float(J[0,0]*J[1,1] - J[0,1]*J[1,0])
            if abs(det) < 1e-16 and use_pseudoinverse_on_fail:
                step = np.linalg.pinv(J) @ F
                method = "NR + pseudo-inverse"
            else:
                step = np.linalg.solve(J, F)
        except np.linalg.LinAlgError:
            if use_pseudoinverse_on_fail:
                step = np.linalg.pinv(J) @ F
                method = "NR + pseudo-inverse"
            else:
                raise
        alpha = 1.0; tries=0
        while True:
            V_new = V - alpha * step[0]
            sigma_new = sigma - alpha * step[1]
            tries += 1
            if V_new > 0 and sigma_new > 0:
                E_new, d1_new, _ = merton_equity(V_new, sigma_new, D, r, T)
                f1_new = E_new - E_obs
                f2_new = sigma_E * E_new - norm_cdf(d1_new) * sigma_new * V_new
                if max(abs(f1_new), abs(f2_new)) <= max(abs(f1), abs(f2)) or not damping or tries>20:
                    V, sigma = V_new, sigma_new
                    break
            if not damping or tries>20:
                V, sigma = max(V_new, 1e-12), max(sigma_new, 1e-12)
                break
            alpha *= 0.5
    E, d1, d2 = merton_equity(V, sigma, D, r, T)
    PD = norm_cdf(-d2)
    return {"V": float(V), "sigma_A": float(sigma), "E_model": float(E), "d1": float(d1), "d2": float(d2),
            "PD_T": float(PD), "residual_f1": float(E - E_obs),
            "residual_f2": float(sigma_E * E - norm_cdf(d1) * sigma * V),
            "converged": bool(converged), "n_iter": int(k+1), "method": method}

def indicators(V, sigma_A, D, r, T):
    E, d1, d2 = merton_equity(V, sigma_A, D, r, T)
    DD = (math.log(V/D) + (r - 0.5*sigma_A**2)*T) / (sigma_A*math.sqrt(T))
    PD = norm_cdf(-d2)
    risky_debt = V - E
    price_riskfree = D * math.exp(-r*T)
    s = max(-math.log(risky_debt / price_riskfree) / T, 0.0)
    return {"V": float(V), "sigma_A": float(sigma_A), "DD": float(DD), "PD_T": float(PD),
            "spread": float(s), "E_model": float(E), "d1": float(d1), "d2": float(d2)}
