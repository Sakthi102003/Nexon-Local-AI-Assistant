
import sqlite3
from typing import List, Dict, Optional
from config import MEMORY_DB_PATH, BASE_DIR
from utils.logger import log
import os

class MemoryStore:
    def __init__(self):
        self.db_path = MEMORY_DB_PATH
        self._init_db()

    def _init_db(self):
        """Initialize the database with schema."""
        if not os.path.exists(os.path.dirname(self.db_path)):
            os.makedirs(os.path.dirname(self.db_path))
            
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        schema_path = os.path.join(BASE_DIR, "memory", "schema.sql")
        with open(schema_path, 'r') as f:
            schema = f.read()
            cursor.executescript(schema)
            
        conn.commit()
        conn.close()
        log.info("Memory database initialized.")

    def add_memory(self, category: str, content: str):
        """Add a specific memory."""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO memory (category, content) VALUES (?, ?)",
                (category, content)
            )
            conn.commit()
            conn.close()
            log.info(f"Memory added: [{category}] {content}")
            return True
        except Exception as e:
            log.error(f"Failed to add memory: {e}")
            return False

    def get_memories(self, category: Optional[str] = None, limit: int = 5) -> List[Dict]:
        """Retrieve recent memories."""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        
        if category:
            cursor.execute(
                "SELECT * FROM memory WHERE category = ? ORDER BY created_at DESC LIMIT ?",
                (category, limit)
            )
        else:
            cursor.execute(
                "SELECT * FROM memory ORDER BY created_at DESC LIMIT ?",
                (limit,)
            )
            
        rows = cursor.fetchall()
        conn.close()
        return [dict(row) for row in rows]

    def add_project(self, name: str, description: str):
        """Add a project to track."""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO projects (name, description) VALUES (?, ?)",
                (name, description)
            )
            conn.commit()
            conn.close()
            log.info(f"Project added: {name}")
            return True
        except sqlite3.IntegrityError:
            log.warning(f"Project {name} already exists.")
            return False
        except Exception as e:
            log.error(f"Failed to add project: {e}")
            return False

    def get_projects(self) -> List[Dict]:
        """Get all active projects."""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM projects WHERE status = 'active'")
        rows = cursor.fetchall()
        conn.close()
        return [dict(row) for row in rows]

# Global instance
memory = MemoryStore()
