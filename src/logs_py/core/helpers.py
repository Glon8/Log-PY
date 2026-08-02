from datetime import datetime;
import inspect;
import os;


def _getTime():
   date = datetime.now();

   return date.strftime('%H:%M:%S');


def _getinfo():
   frame = inspect.currentframe();
   caller = frame.f_back.f_back;

   if caller is None:
      return {'path': 'unknown', 'line': 'unknown'};

   fullPath = caller.f_code.co_filename;
   line = caller.f_lineno;
   path = os.path.basename(fullPath);

   return {'path': path, 'line': line};
