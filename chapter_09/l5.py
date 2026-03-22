from enum import Enum

DocFormat = Enum("DocFormat", ["PDF", "TXT", "MD", "HTML"])

# don't touch above this line


def convert_format(content, from_format, to_format):
    match (from_format, to_format):
        case (DocFormat.MD, DocFormat.HTML):
            heading = content.lstrip("# ").strip()
            return f"<h1>{heading}</h1>"

        case (DocFormat.TXT, DocFormat.PDF):
            return f"[PDF] {content} [PDF]"

        case (DocFormat.HTML, DocFormat.MD):
            l_rem = content.lstrip("<h1>")
            line = l_rem.rstrip("</h1>")
            return f"# {line}"

        case _:
            raise Exception("invalid type")
