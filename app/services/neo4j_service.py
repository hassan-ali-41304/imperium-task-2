from app.database.neo4j_connection import Neo4jDriver

class GraphService:

    @staticmethod
    def save_chat(user, prompt, response, latency):

        query = """
        MERGE (u:User {name: $user})
        ON CREATE SET u.id = randomUUID()

        CREATE (p:Prompt {text: $prompt})
        CREATE (r:Response {text: $response, latency: $latency})

        MERGE (u)-[:ASKED]->(p)
        MERGE (p)-[:GENERATED]->(r)
        """

        def run_query(tx):
            tx.run(
                query,
                user=user,
                prompt=prompt,
                response=response,
                latency=latency
            )

        with Neo4jDriver.get_session() as session:
            session.execute_write(run_query)