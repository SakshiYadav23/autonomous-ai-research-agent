
import ast
import operator

# Only allow safe mathematical operations
OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.USub: operator.neg,
}


def calculate(expression):
    """
    Safely evaluates basic mathematical expressions.
    Example: calculate("100 * 5 / 2")
    """

    try:
        tree = ast.parse(expression, mode="eval")

        def evaluate(node):
            if isinstance(node, ast.Constant) and type(node.value) in (int, float):
                return node.value

            if isinstance(node, ast.BinOp) and type(node.op) in OPERATORS:
                left = evaluate(node.left)
                right = evaluate(node.right)

                # Prevent excessively large calculations
                if isinstance(node.op, ast.Pow) and abs(right) > 10:
                    raise ValueError("Exponent is too large")

                return OPERATORS[type(node.op)](left, right)

            if isinstance(node, ast.UnaryOp) and type(node.op) in OPERATORS:
                return OPERATORS[type(node.op)](evaluate(node.operand))

            raise ValueError("Unsupported mathematical expression")

        result = evaluate(tree.body)
        return {"success": True, "result": result}

    except Exception as error:
        return {"success": False, "error": str(error)}
