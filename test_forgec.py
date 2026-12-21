import pathlib, subprocess, tempfile, unittest
class CompilerTests(unittest.TestCase):
    def test_compiler(self):
        with tempfile.TemporaryDirectory() as d:
            p=pathlib.Path(d)
            exe=p/"forgec"
            subprocess.run(["cc","-std=c11","-Wall","-Wextra","FORGEC.c","-o",str(exe)],check=True)
            src=p/"input.fc"
            out=p/"demo"
            src.write_text("print 2+3*4; print (2+3)*4;")
            subprocess.run([str(exe),str(src),str(out)],check=True)
            self.assertEqual(subprocess.check_output([str(out)],text=True),"14\n20\n")
            src.write_text("print 1/0;")
            self.assertNotEqual(subprocess.run([str(exe),str(src),str(out)],capture_output=True).returncode,0)
if __name__=="__main__": unittest.main()
