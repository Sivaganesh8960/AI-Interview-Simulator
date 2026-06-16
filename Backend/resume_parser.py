from pypdf import PdfReader
import re




def clean_text(text):

    text = text.replace(
        "\x00",
        ""
    )


    text = re.sub(
        r"\s+",
        " ",
        text
    )


    return text.strip()








def extract_resume(file):


    try:


        reader = PdfReader(file)



        text_parts = []



        for page in reader.pages:


            page_text = page.extract_text()



            if page_text:


                text_parts.append(
                    page_text
                )



        text = "\n".join(
            text_parts
        )



        text = clean_text(
            text
        )



        # prevent huge resumes
        # keeps enough information for interview

        if len(text) > 12000:

            text = text[:12000]



        return text



    except Exception as e:


        print(
            "Resume parsing error:",
            e
        )


        return ""