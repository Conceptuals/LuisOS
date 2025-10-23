from flask import Flask, render_template_string, request, jsonify
import sys
import io

#WIP NOT FINISHED

import main  

app = Flask(__name__)

HTML_TEMPLATE = """<!DOCTYPE html>
<html>
<head>
  <title>LuisOS Web Shell</title>
  <style>
    body {background:#121212;color:#00ff99;font-family:monospace;padding:20px;}
    #terminal {background:#000;padding:10px;height:400px;overflow-y:scroll;border-radius:10px;white-space:pre-wrap;}
    input {width:100%;background:#111;color:#0f0;border:none;padding:10px;font-family:monospace;}
  </style>
</head>
<body>
  <h2>LuisOS Web Shell</h2>
  <div id="terminal"></div>
  <form id="cmdForm">
    <input type="text" id="cmdInput" placeholder="Enter command..." autocomplete="off" />
  </form>
  <script>
    const form=document.getElementById('cmdForm');
    const input=document.getElementById('cmdInput');
    const term=document.getElementById('terminal');
    form.onsubmit=async e=>{
      e.preventDefault();
      const cmd=input.value;
      term.innerHTML+=`$ ${cmd}\\n`;
      input.value='';
      const res=await fetch('/run',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({command:cmd})});
      const data=await res.json();
      term.innerHTML+=data.output+"\\n";
      term.scrollTop=term.scrollHeight;
    };
  </script>
</body>
</html>"""

@app.route('/')
def index():
    return render_template_string(HTML_TEMPLATE)

@app.route('/run', methods=['POST'])
def run_command():
    cmd = request.json.get('command', '').strip()
    if not cmd:
        return jsonify({'output': ''})

    
    buf = io.StringIO()
    sys.stdout = buf
    sys.stderr = buf
    try:
        
        if hasattr(main, 'handle_command'):
            main.handle_command(cmd)
        elif hasattr(main, 'run_command'):
            main.run_command(cmd)
        else:
            print(f"Unknown command: {cmd}")
    except Exception as e:
        print(f"Error: {e}")
    finally:
        sys.stdout = sys.__stdout__
        sys.stderr = sys.__stderr__

    output = buf.getvalue().strip()
    return jsonify({'output': output or '(no output)'})

if __name__ == '__main__':
    print("🌐 Starting LuisOS Web Shell at http://localhost:5000 ...")
    app.run(debug=True)
