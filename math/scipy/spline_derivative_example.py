import numpy as np
import matplotlib.pyplot as plt
from scipy.interpolate import UnivariateSpline

# 1. Definir o importar tus datos discretos (Ejemplo: f(x) = x^2 con un poco de ruido)
np.random.seed(42)  # Para reproducibilidad
x_datos = np.linspace(0, 10, 11)
# Añadimos un pequeño ruido aleatorio para simular datos reales/experimentales
ruido = np.random.normal(0, 1.5, size=x_datos.shape)
y_datos = x_datos**2 + ruido

# 2. Calcular el ajuste por Spline de segundo orden (k=2)
# El parámetro 's' es el factor de suavizado:
# s=0 fuerza al spline a pasar exactamente por todos los puntos (interpolación).
# s>0 suaviza los datos si tienen ruido (ajuste por mínimos cuadrados).
spline_cuadratico = UnivariateSpline(x_datos, y_datos, k=2, s=5)

# 3. Derivar el spline automáticamente
# El método .derivative() devuelve una nueva función que representa la derivada exacta del spline
derivada_spline = spline_cuadratico.derivative()

# 4. Evaluar el spline y su derivada en un rango continuo fino para graficar
x_continuo = np.linspace(0, 10, 200)
y_spline = spline_cuadratico(x_continuo)
y_derivada = derivada_spline(x_continuo)

# --- Visualización de los Resultados ---
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))

# Gráfico 1: Ajuste del Spline sobre los datos discretos
ax1.scatter(x_datos, y_datos, color='red', zorder=5, label='Datos discretos (con ruido)')
ax1.plot(x_continuo, x_continuo**2, '--', color='gray', label='Función real teórica ($x^2$)')
ax1.plot(x_continuo, y_spline, color='blue', linewidth=2, label='Ajuste Spline (Grado 2)')
ax1.set_title('Ajuste por Spline Cuadrático')
ax1.set_xlabel('X')
ax1.set_ylabel('Y')
ax1.legend()
ax1.grid(True)

# Gráfico 2: Derivada analítica del Spline
ax2.plot(x_continuo, 2*x_continuo, '--', color='gray', label='Derivada real teórica ($2x$)')
ax2.plot(x_continuo, y_derivada, color='green', linewidth=2, label='Derivada calculada del Spline')
ax2.set_title('Estimación de la Derivada')
ax2.set_xlabel('X')
ax2.set_ylabel("f'(X)")
ax2.legend()
ax2.grid(True)

plt.tight_layout()
plt.show()

# Ejemplo de cómo evaluar en un punto específico (por ejemplo, x = 5.5)
punto = 5.5
print(f"Valor estimado del spline en x={punto}: {spline_cuadratico(punto):.4f}")
print(f"Derivada estimada en x={punto}: {derivada_spline(punto):.4f} (Teórico ideal: {2*punto})")
