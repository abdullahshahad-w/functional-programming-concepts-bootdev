def create_markdown_image(alt_text):
    image_syn = f"![{alt_text}]"
    def with_url(url):
        nonlocal image_syn

        url = url.replace("(", "%28")
        url = url.replace(")", "%29")

        image_syn += f"({url})"

        def with_url_title(title=None):
            nonlocal image_syn
            if title == None:
                return image_syn
            else:
                new_syn = image_syn[:-1]

                title = f"\"{title}\""

                new_syn += " " + title + ")"

            return new_syn

        return with_url_title

    return with_url
