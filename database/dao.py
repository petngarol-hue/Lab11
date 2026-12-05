from dataclasses import dataclass
from unittest import result

import database
from database.DB_connect import DBConnect
from UI.view import View
from model.tratta import Tratta
from model.stazione import Stazione

@dataclass
class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.


        """
    @staticmethod
    def get_anno(self,anno):
        cnx=DBConnect.get_connection()

        if cnx is None:
            print("Database non trovato")
        cursor = cnx.cursor(dictionary=True)


        query = """SELECT * 
                   FROM tratta
                   WHERE anno <= %s
    """
        cursor.execute(query, (anno,) )

        result=[]
        for row in cursor:
            result.append(Tratta(row["id"] ,row["id_stazione1"],row["id_stazione2"],row["distanza"],row["tipo"],row["anno"]))

        cursor.close()
        cnx.close()

        return result

    @staticmethod
    def get_all_train(self):
        cnx=DBConnect.get_connection()
        if cnx is None:
            print("Database non trovato")
        cursor=cnx.cursor(dictionary=True)
        query ="""
            SELECT * 
            FROM stazione
            
        """
        cursor.execute(query)
        result=[]
        for row in cursor:
            result.append(Stazione(row["id"], row["nome"] , row["localita"], row["altitudine"] ,row["binari"] ,row["attiva"]))
        cursor.close()
        cnx.close()

        return result


