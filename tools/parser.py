import javalang
from javalang.tree import MethodInvocation, ClassDeclaration, MethodDeclaration
import re

class JavaParser:
    def __init__(self):
        pass

    def parse_code(self, code_string):
        """
        Parses Java code string into an AST.
        """
        try:
            # Wrap in class if it's just a snippet (heuristic)
            if "class " not in code_string:
                code_string = f"class Snippet {{ void snippetMethod() {{ {code_string} }} }}"
            
            tree = javalang.parse.parse(code_string)
            return tree
        except javalang.parser.JavaSyntaxError as e:
            return {"error": str(e), "line": e.description}

    def _recursive_to_string(self, node):
        if node is None:
            return ""
        if isinstance(node, javalang.tree.Literal):
            return str(node.value)
        if isinstance(node, javalang.tree.MemberReference):
            return node.member
        if isinstance(node, javalang.tree.MethodInvocation):
            args = [self._recursive_to_string(a) for a in node.arguments]
            qualifier = f"{node.qualifier}." if node.qualifier else ""
            return f"{qualifier}{node.member}({', '.join(args)})"
        if isinstance(node, str):
            return node
        return str(node)

    def extract_interactions(self, tree):
        """
        Walks the AST to find MethodInvocations that match Selenium patterns.
        """
        interactions = []
        if isinstance(tree, dict) and "error" in tree:
            return interactions

        for path, node in tree.filter(MethodInvocation):
            interaction = {
                "object": str(node.qualifier) if node.qualifier else "this",
                "method": node.member,
                "args": [self._recursive_to_string(arg) for arg in node.arguments],
                "original_expr": self._recursive_to_string(node)
            }
            interactions.append(interaction)
        return interactions

if __name__ == "__main__":
    # Test
    code = """
    public class Test {
        public void login() {
            driver.findElement(By.id("user")).sendKeys("admin");
            driver.findElement(By.id("pass")).click();
        }
    }
    """
    parser = JavaParser()
    tree = parser.parse_code(code)
    print("Parsed Successfully")
    print(parser.extract_interactions(tree))
