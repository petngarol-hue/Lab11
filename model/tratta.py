from dataclasses import dataclass


@dataclass
class Tratta:
    id:int
    id_stazione1:int
    id_stazione2:int
    distanza:int
    distanza:int
    tipo:str
    anno:int

    def __repr__(self) -> str:
        return f"Tratta:{self.id} che va dalla stazione {self.id_stazione1} a stazione {self.id_stazione2} dall'anno {self.anno}"

    def __hash__(self) -> int:
        return hash(self.id)