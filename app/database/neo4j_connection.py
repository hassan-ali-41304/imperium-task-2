from neo4j import GraphDatabase
from app.config.settings import settings

class Neo4jDriver:

    driver = GraphDatabase.driver(
        settings.NEO4J_URI,
        auth=(settings.NEO4J_USER, settings.NEO4J_PASSWORD)
    )

    driver.verify_connectivity()

    @staticmethod
    def get_session():
        return Neo4jDriver.driver.session()