from pathlib import Path
import win32com.client
R=Path.cwd();out=R/'.workflow-tests/mp-tomp';out.mkdir(parents=True,exist_ok=True)
app=win32com.client.DispatchEx('Word.Application');app.Visible=False;app.DisplayAlerts=0
try:
 for p in (R/'01-thesis/drafts').glob('*.docx'):
  d=app.Documents.Open(str(p.resolve()),ReadOnly=True,AddToRecentFiles=False)
  try:d.ExportAsFixedFormat(str((out/(p.stem+'.pdf')).resolve()),17)
  finally:d.Close(False)
finally:app.Quit()
print('Word render completed')
