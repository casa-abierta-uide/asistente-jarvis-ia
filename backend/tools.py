# File: tools.py - Purpose: This file handles Tools functionality.

execute_shell_command_tool = {
    "name": "execute_shell_command",
    "description": "Ejecuta un comando de terminal (PowerShell) en el sistema. Úsalo para buscar archivos, abrir programas o realizar tareas del sistema operativo.",
    "parameters": {
        "type": "OBJECT",
        "properties": {
            "command": {
                "type": "STRING",
                "description": "El comando de PowerShell a ejecutar."
            }
        },
        "required": ["command"]
    }
}

write_file_tool = {
    "name": "write_file",
    "description": "Escribe contenido en un archivo en la ruta especificada. Sobrescribe si ya existe.",
    "parameters": {
        "type": "OBJECT",
        "properties": {
            "path": {
                "type": "STRING",
                "description": "La ruta del archivo en la que escribir."
            },
            "content": {
                "type": "STRING",
                "description": "El contenido a escribir en el archivo."
            }
        },
        "required": ["path", "content"]
    }
}

read_directory_tool = {
    "name": "read_directory",
    "description": "Enumera el contenido de un directorio (carpeta).",
    "parameters": {
        "type": "OBJECT",
        "properties": {
            "path": {
                "type": "STRING",
                "description": "La ruta del directorio a enumerar."
            }
        },
        "required": ["path"]
    }
}

read_file_tool = {
    "name": "read_file",
    "description": "Lee el contenido de un archivo de texto.",
    "parameters": {
        "type": "OBJECT",
        "properties": {
            "path": {
                "type": "STRING",
                "description": "La ruta del archivo a leer."
            }
        },
        "required": ["path"]
    }
}

tools_list = [{"function_declarations": [
    execute_shell_command_tool,
    write_file_tool,
    read_directory_tool,
    read_file_tool
]}]


