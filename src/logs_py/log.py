from .core.config import _DEBUG, _CONFIG;
from .core.helpers import _getTime, _getInfo;

def log(*args):
   if _DEBUG is False:
      return;

   if len(args) == 1 and isinstance(args[0], dict) and args[0]:
      arguments = [];
      tag = args[0]['tag'];
      info = _getInfo();

      if _CONFIG['timestamp'] is True:
         arguments.append(f'[{_getTime()}]');
      if tag != None and isinstance(tag, str):
         if tag == 'i':
            arguments.append(f'[INFO]');
         elif tag == 'w':
            arguments.append(f'[WARNING]');
         elif tag == 'e':
            arguments.append(f'[ERROR]');
         else:
            arguments.append(f'[{tag}]');
      if _CONFIG['path'] is True:
         arguments.append(f'[{info['path']}]');
      if _CONFIG['line'] is True:
         arguments.append(f'[{info['line']}]');

      arguments.append(args[0]['data']);

      print(*arguments);
   else:
      print(*args);
