from llama_index.core.tools import FunctionTool
from root import ROOT, DATA
import os

note_file = os.path.join(ROOT, DATA, 'notes.txt')

def save_note(note):
    if not os.path.exists(note_file):
        open(note_file, 'w')
    
    with open(note_file, "a") as f:
        f.writelines([note + '\n'])

    return 'note saved'


note_engine = FunctionTool.from_defaults(
    fn=save_note,
    name='note_saver',
    description='LOCAL STORAGE: Save text notes to local file system (offline storage)'
)