from enum import Enum

#defines the type of operation for the program
operate_mode= Enum('Operation',[('CREATE', 0), ('READ',1), ('UPDATE',2), ('DELETE',3)])
dependency_states=Enum('Dependencies',[('DISC_CREATED', 0), ('SKILL_CREATED',1), ('QUEST_CREATED',2), ('NO_EXISTING_STRUCTURE', 3)])


#Collects states for the parser to use in a command 
def command_dispatch():
    return

# Defines the top level executions needed to create a displine
def create_displine():
    return


# Defines the top level executions needed to create a quest
def create_quest():
    return

# Defines the top level executions needed to create a skill
def create_skill():
    return

#Parses if correct objects have been created to continue command execution
def parse_command_dependencies():
    return
