import numpy as np
from sklearn.preprocessing import MinMaxScaler
from qiskit.circuit.library import ZZFeatureMap
from qiskit_machine_learning.kernels import FidelityQuantumKernel
from qiskit_machine_learning.algorithms import QSVC


class SensoryOverloadPredictor:
    def __init__(self):
        self.scaler = MinMaxScaler(feature_range=(0, np.pi))
        X_treino = np.array([
            [58.0, 2.1, 48.0, 4.0],
            [52.0, 2.5, 52.0, 6.0],
            [39.0, 3.6, 58.0, 5.0],
            [25.0, 7.2, 82.0, 28.0],
            [21.0, 8.4, 86.0, 34.0],
            [28.0, 6.8, 79.0, 22.0],
        ])
        y_treino = np.array([0, 0, 0, 1, 1, 1])

        X_scaled = self.scaler.fit_transform(X_treino)
        feature_map = ZZFeatureMap(feature_dimension=4, reps=2, entanglement="linear")
        quantum_kernel = FidelityQuantumKernel(feature_map=feature_map)

        self.qsvc = QSVC(quantum_kernel=quantum_kernel)
        self.qsvc.fit(X_scaled, y_treino)

    def predict(self, hrv_rmssd: float, eda_us: float, dba: float, flicker_pct: float) -> dict:
        sample = self.scaler.transform([[hrv_rmssd, eda_us, dba, flicker_pct]])
        risk = int(self.qsvc.predict(sample)[0])
        return {
            "risk_level": risk,
            "status": "Atenção: Sugerir Pausa" if risk == 1 else "Estável",
            "quanta_state": "amber_alert" if risk == 1 else "calm_default",
        }
