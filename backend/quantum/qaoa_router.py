from qiskit_optimization import QuadraticProgram
from qiskit_optimization.converters import QuadraticProgramToQubo
from qiskit_algorithms import QAOA
from qiskit_algorithms.optimizers import COBYLA
from qiskit.primitives import StatevectorSampler
from qiskit_optimization.algorithms import MinimumEigenOptimizer


def solve_sensory_route(w_t: float = 1.0, w_db: float = 2.5, w_fl: float = 2.0) -> dict:
    trechos = {
        "x0": ("Rua Arborizada", 6, 48, 4),
        "x1": ("Parque Municipal", 5, 46, 2),
        "x2": ("Av. Central", 4, 84, 35),
        "x3": ("Terminal Lotado", 5, 88, 30),
    }

    qp = QuadraticProgram("Roteamento_Sensorial_RotaQ")
    for var in trechos:
        qp.binary_var(name=var)

    linear_cost = {
        var: (w_t * t + w_db * (db / 10.0) + w_fl * (fl / 10.0))
        for var, (_, t, db, fl) in trechos.items()
    }
    qp.minimize(linear=linear_cost)

    qp.linear_constraint(linear={"x0": 1, "x1": 1, "x2": 1, "x3": 1}, sense="==", rhs=2, name="rota_completa")
    qp.linear_constraint(linear={"x0": 1, "x1": -1}, sense="==", rhs=0, name="continuidade_A")
    qp.linear_constraint(linear={"x2": 1, "x3": -1}, sense="==", rhs=0, name="continuidade_B")

    qubo = QuadraticProgramToQubo(penalty=50.0).convert(qp)
    qaoa = QAOA(sampler=StatevectorSampler(), optimizer=COBYLA(maxiter=80), reps=2)
    resultado = MinimumEigenOptimizer(qaoa).solve(qubo)

    chosen = [trechos[k] for k, v in resultado.variables_dict.items() if v > 0.5]
    total_time = sum(item[1] for item in chosen)
    avg_db = round(sum(item[2] for item in chosen) / max(len(chosen), 1), 1)
    avg_fl = round(sum(item[3] for item in chosen) / max(len(chosen), 1), 1)

    return {
        "nodes": ["Origem"] + [item[0] for item in chosen] + ["Destino"],
        "estimated_time_min": total_time,
        "avg_dba": avg_db,
        "avg_flicker_pct": avg_fl,
        "solver": "QAOA_StatevectorSampler_p2",
        "sensory_load_score": round(resultado.fval / 100.0, 2),
    }
