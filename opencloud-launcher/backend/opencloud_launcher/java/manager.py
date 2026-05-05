import shutil
import subprocess


class JavaManager:
    def find_java(self) -> str | None:
        return shutil.which("java")

    def java_version(self, java_bin: str) -> int | None:
        proc = subprocess.run([java_bin, "-version"], capture_output=True, text=True)
        output = proc.stderr + proc.stdout
        if 'version "' not in output:
            return None
        raw = output.split('version "', 1)[1].split('"', 1)[0]
        major = raw.split(".")[0]
        if major == "1":
            return int(raw.split(".")[1])
        return int(major)

    def ensure_java(self, supported: list[int]) -> str:
        java = self.find_java()
        if not java:
            return "Java no encontrado. Ejecutar bootstrap de instalación."
        version = self.java_version(java)
        if version not in supported:
            return f"Java encontrado ({version}) fuera de rango {supported}."
        return f"{java} (Java {version})"
