from model.model import Model
from UI.view import View

m=Model()
m.build_graph(1960)
m.get_reachable(1)