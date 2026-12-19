# Co-occurrence_Fragment_Distributions_for_Genomes - software implementation of the Co-occurrence Fragment Distributions approach, designed bacterial genome characterization.
# Copyright (C) 2026 Emiliano Maresi
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program. If not, see <https://www.gnu.org/licenses/>.

RF_PARAMS = {
    "n_estimators": 100,
    "max_depth": 5,
    "max_features": "sqrt",
    "min_samples_split": 5,
    "random_state": 42
}

# NOTE: "tree_metod": "hist" is a faster tree building, uses histogram-based split finding and it's usually the preferred choice for structured/tabular data.
XGB_PARAMS = {
    "n_estimators": 150,
    "max_depth": 3,
    "learning_rate": 0.05,
    "subsample": 0.8,
    "colsample_bytree": 0.8,
    "reg_lambda": 1.0,
    "random_state": 42,
    "eval_metric": "mlogloss",
    "tree_method": "hist"    	
}

MLP_PARAMS = {
    "hidden_layer_sizes": (50,),
    "alpha": 1e-3,
    "activation": "relu",
    "max_iter": 300,
    "early_stopping": True,
    "random_state": 42
}

