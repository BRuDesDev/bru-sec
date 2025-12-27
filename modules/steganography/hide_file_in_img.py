import subprocess

#  File MUST be in .RAR format
file_name = "file"
path_to_file = f"/dropbox/{file_name}"

path_to_img = f"/dropbox/image.jpg"

output_image = "cover-image.jpg"

# Run the command
cmd = f'copy /b "{path_to_img}" + "{path_to_file}" "{output_image}"'
subprocess.run(cmd, shell=True)

print(f"[+] File hidden successfully in {output_image}")
