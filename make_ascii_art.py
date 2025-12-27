import requests

font_list = ["georgia11", "goofy", "graceful", "lean", "nipples", "pawp", "poison", "Elite", "doom"]

default_banner_text = "BRu Security"
default_banner_font = "georgia11"
banner_gen_url = f"https://fastapi-text-asciify-npt1siwyq-ganmahmud.vercel.app/api/?text={default_banner_text}&font={default_banner_font}"

## net-map: goofy, georgia11


def get_text_in_font(banner_text=str, banner_font=str) -> str:
    """
      Call the FastAPI endpoint to retrieve ASCII art of user's given text,
       in the user's given font. Inputs: text and font, and returns: art
    """
    url = f"https://fastapi-text-asciify-npt1siwyq-ganmahmud.vercel.app/api/?text={banner_text}&font={banner_font}"
    print(f"Making request to {url}")

    try:
        response = requests.get(url)
        # print(f"Response status code: {response.status_code}")
        # print(f"Raw response text:\n{response.text}\n--- End of response ---")
        # Safely attempt JSON parsing
        data = response.json()  # This will raise a ValueError if response is not valid JSON
        banner_art = data.get('art', "")

        return banner_art

        # If we aren't successful in retrieving any art, return blank string
    except Exception as e:
        print(f"Error generating ASCII art: {e}")
        return ""


# FOr testing - To see many fonts quickly using the same word
def print_in_all_fonts(example_text=str) -> None:
    """
      For each font in font_list, call the FastAPI endpoint to retrieve
      ASCII art of banner_text. Print out a dictionary of
      { 'font_name': 'ASCII art' } pairs.
    """
    banner_text = example_text
    # Try to request from fast api
    try:
        for font in font_list:
            response = requests.get(
                f"https://fastapi-text-asciify-npt1siwyq-ganmahmud.vercel.app/api/?text={example_text}&font={font}")
            res_json = (response.json())
            example_art = res_json.get('art', "")
            print(example_art)
    except Exception as e:
        print(f"Error generating ASCII art: {e}")



ascii_4 = print_in_all_fonts("Cloaked")
ascii_5 = print_in_all_fonts("BreachWatch")
ascii_6 = print_in_all_fonts("PacketProbe")
ascii_7 = print_in_all_fonts("VaultGuard")
ascii_8 = print_in_all_fonts("SentinelAI")
ascii_9 = print_in_all_fonts("LootLocker")
ascii_10 = print_in_all_fonts("ReconRig")

i = 0
for art in range(11):
    print(f"ascii_{i}")
    i += 1