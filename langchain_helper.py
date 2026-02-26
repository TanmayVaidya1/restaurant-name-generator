from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Create LLM
llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0.7
)

# Create output parser
parser = StrOutputParser()


def generate_restaurant_name_and_items(cruisine):
    # Prompt 1: Restaurant Name
    template_restaurant_name = PromptTemplate.from_template(
        "I want to open a restaurant for {cuisine} food. "
        "Suggest a fancy name for this. Only one name please."
    )

    # Prompt 2: Menu Items
    template_menu_items = PromptTemplate.from_template(
        "Suggest some menu items for {restaurant_name}. "
        "Return it as a comma-separated list."
    )

    # Chain 1
    restaurant_name_chain = template_restaurant_name | llm | parser

    # Chain 2
    menu_items_chain = template_menu_items | llm | parser

    # Sequential chaining (NEW STYLE)
    def get_menu_items(data):
        restaurant_name = data["restaurant_name"]
        menu_items = menu_items_chain.invoke({"restaurant_name": restaurant_name})
        return {"restaurant_name": restaurant_name, "menu_items": menu_items}
    
    chain = (
        restaurant_name_chain
        | (lambda name: {"restaurant_name": name})
        | get_menu_items
    )

    # Invoke
    response = chain.invoke({"cuisine": cruisine})
    
    return response

if __name__ == "__main__":
    # Example usage
    cuisine_type = "Italian"
    result = generate_restaurant_name_and_items(cuisine_type)
    print(result)