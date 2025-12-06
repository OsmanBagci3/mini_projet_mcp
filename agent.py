from mcp.server.fastmcp import FastMCP
import psutil

# 1. On initialise le serveur MCP
# C'est le nom qui apparaitra dans les logs
mcp = FastMCP("SysAdmin Agent")

# 2. On définit un "Outil" (Tool)
# Le décorateur @mcp.tool() signale à Claude que c'est une fonction qu'il peut utiliser.
# La description (docstring) est CRUCIALE : c'est ce que l'IA lit pour savoir QUAND l'utiliser.

@mcp.tool()
def lire_ressources_systeme() -> str:
    """
    Retourne l'utilisation actuelle du CPU et de la RAM en pourcentage.
    Utilise cet outil quand l'utilisateur demande si l'ordinateur est chargé ou lent.
    """
    cpu_percent = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory()
    
    return f"CPU: {cpu_percent}% | RAM: {memory.percent}% (Utilisé: {memory.used / (1024**3):.2f} GB)"

# 3. Lancement du serveur
if __name__ == "__main__":
    mcp.run()