# import subprocess

# prompt = "cambiale el nombre de este archivo a git-update.sh por hola1.sh"

# cmd = f"cursor agent --stream-partial-output --output-format stream-json -p {prompt}"


# result = subprocess.run(cmd, shell=True, capture_output=True, text=True)

# print(result.stdout)

import subprocess
import json

def run_with_streaming(cmd):
    """Ejecuta un comando y devuelve el resultado, mostrando output en tiempo real"""
    process = subprocess.Popen(
        cmd,
        shell=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        bufsize=1
    )
    
    output_lines = []
    for line in process.stdout:
        line = line.strip()
        if line:
            print(line)  # Mostrar en tiempo real
            output_lines.append(line)
    
    process.wait()
    return process.returncode, '\n'.join(output_lines)

prompt = "cambiale el nombre de este archivo a git-update.sh por hola.sh"
cmd = f"cursor agent --stream-partial-output --output-format stream-json -p {prompt}"

return_code, output = run_with_streaming(cmd)
print(f"\nProcess exited with code: {return_code}")