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

#import joblib
from sklearn.ensemble import RandomForestClassifier

class RandomForestModel:
    
    def __init__(self, **kwargs):
        self.model = RandomForestClassifier(**kwargs)

    def train(self, X_train, y_train):
        self.model.fit(X_train, y_train)

    def predict(self, X_test):
        return self.model.predict(X_test)

    def score(self, X_test, y_test):
        return self.model.score(X_test, y_test)

    """
    def save(self, filepath):
        #Save the trained model to a file
        joblib.dump(self.model, filepath)

    @classmethod
    def load(cls, filepath):
        #Load a model from a file and return an instance of RandomForestModel
        instance = cls()              # create a new instance
        instance.model = joblib.load(filepath)  # replace its model with loaded one
        return instance
    """
