# -*- coding: utf-8 -*-
'''Interpolation of permanent formwork maximum span.'''

__author__= "Luis C. Pérez Tato (LCPT)"
__copyright__= "Copyright 2026, LCPT"
__license__= "GPL"
__version__= "3.0"
__email__= "l.pereztato@ciccp.es"

import numpy as np

import numpy as np
from scipy.interpolate import RegularGridInterpolator

depth= [120e-3, 140e-3, 160e-3, 180e-3, 200e-3, 220e-3, 240e-3, 260e-3, 280e-3, 300e-3]
thickness= [0.7e-3, 0.8e-3, 1e-3, 1.2e-3]

span = [
    [1.09, 1.03, 0.98, 0.94, 0.90, 0.86, 0.83, 0.81, 0.78, 0.76],
    [1.17, 1.11, 1.05, 1.01, 0.97, 0.93, 0.90, 0.87, 0.84, 0.82],
    [1.32, 1.25, 1.19, 1.14, 1.09, 1.05, 1.01, 0.98, 0.95, 0.92],
    [1.45, 1.37, 1.31, 1.25, 1.20, 1.16, 1.12, 1.08, 1.05, 1.02]
]

interpolator = RegularGridInterpolator(
    (thickness, depth),
    span,
    method="linear",
    bounds_error= False,
    fill_value= None,
)
# Check results.
points= list()
for i in range(0, 4):
    for j in range(0, 10):
        points.append([thickness[i], depth[j]])
np_points= np.array(points)

values = list(interpolator(np_points))
v_array= [values[i:i + 10] for i in range(0, len(values), 10)]
err= 0.0
for row, row_ref in zip(v_array, span):
    for v, v_ref in zip(row, row_ref):
        err+= (v-v_ref)**2
print('values: ', v_array)
print('error: ', err)
