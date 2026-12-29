class grreeter:
    """a simple class not greets users."""
    def greet(self,name):
        """return a peronalized greeting message."""
        return f"hello.{name}!"
help(grreeter)
help(grreeter.greet)