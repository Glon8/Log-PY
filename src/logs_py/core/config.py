_DEBUG = True;

_CONFIG = { timestamp: True, path:True, line: True };

def debugOff():
  _DEBUG = False;

def setDebug(state):
   if isinstance(state, bool):
      _DEBUG = state;

def _setValidBool(var):
   if var != None and isinstance(var, bool):
      _CONFIG = var;

def setState(settings):
   if settings == None and !isinstance(settings, dict):
      return;

   _setValidBool(settings['timestamp']):

   _setValidBool(settings['path']):

   _setValidBool(settings['line']):
