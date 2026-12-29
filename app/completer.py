import readline


def completer(text,stat):
    list_of_command=[
        "add_tool","show_list","search_tool","exit","clear","help"
    ]
    matches=[i for i in list_of_command if i.startswith(text)]
    if stat < len(matches):
        return matches[stat]
    return None
def completer_setup():
    readline.set_completer(completer)
    readline.parse_and_bind("tab:complete")