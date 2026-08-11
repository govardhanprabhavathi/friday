from .system_tools import list_directory, read_file
# import other tools as needed

def get_all_tools():
    """Returns a list of all available tools for the agent to use."""
    return [
        list_directory,
        read_file
    ]
