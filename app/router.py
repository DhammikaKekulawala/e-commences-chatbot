# from semantic_router import Route, SemanticRouter
# from semantic_router.encoders import HuggingFaceEncoder

# encoder = HuggingFaceEncoder(
#     name="sentence-transformers/all-MiniLM-L6-v2"
# )

# faq = Route(
#     name='faq',
#     utterances=[
#         "What is the return policy of the products?",
#         "Do I get discount with the HDFC credit card?",
#         "How can I track my order?",
#         "What payment methods are accepted?",
#         "How long does it take to process a refund?",
#     ]
# )

# sql = Route(
#     name='sql',
#     utterances=[
#         "Show me all orders in the last 7 days",
#         "List the products with price > 1000",
#         "Get top 10 selling items",
#         "Retrieve customer details by ID",
#         "What is the total revenue for August?",
#     ]
# )

# routes = [faq, sql]

# # Initialize router
# router = SemanticRouter(routes=routes, encoder=encoder)

# # Build index
# router.sync("local")

# if __name__ == "__main__":
#     print(router("What is your policy on defective products?").name)
#     print(router("Pink Puma shoes in price range 5000 to 10000").name)









# from semantic_router import Route, SemanticRouter
# from semantic_router.encoders import HuggingFaceEncoder
# import numpy as np
# from sklearn.metrics.pairwise import cosine_similarity

# # Initialize encoder
# encoder = HuggingFaceEncoder(
#     name="sentence-transformers/all-MiniLM-L6-v2"
# )

# # Create routes
# faq = Route(
#     name='faq',
#     utterances=[
#         "What is the return policy of the products?",
#         "Do I get discount with the HDFC credit card?",
#         "How can I track my order?",
#         "What payment methods are accepted?",
#         "How long does it take to process a refund?",
#         "What is your policy on defective products?",
#         # "return policy",
#         # "refund policy",
#         # "defective items",
#         # "damaged products",
#         # "policy on defective",
#         # "defective product policy"
#     ]
# )

# sql = Route(
#     name='sql',
#     utterances=[
#         "Show me all orders in the last 7 days",
#         "List the products with price > 1000",
#         "Get top 10 selling items",
#         "Retrieve customer details by ID",
#         "What is the total revenue for August?",
#         "Pink Puma shoes in price range 5000 to 10000",
#         # "show products",
#         # "find items",
#         # "search shoes",
#         # "price range",
#         # "product search",
#         # "filter by price",
#         # "shoes under 10000",
#         # "products between price",
#         # "Puma shoes price range",
#         # "shoes 5000 to 10000"
#     ]
# )

# routes = [faq, sql]

# # Method 1: Try with explicit index initialization
# def create_router_method1():
#     try:
#         router = SemanticRouter(routes=routes, encoder=encoder)
        
#         # Force index creation by accessing internal methods
#         if hasattr(router, 'index'):
#             if hasattr(router.index, 'add'):
#                 print("Manually adding routes to index...")
#                 all_utterances = []
#                 route_map = []
#                 for route in routes:
#                     for utterance in route.utterances:
#                         all_utterances.append(utterance)
#                         route_map.append(route.name)
                
#                 # Get embeddings for all utterances
#                 embeddings = encoder(all_utterances)
#                 print(f"Generated {len(embeddings)} embeddings")
                
#                 # Add to index if possible
#                 try:
#                     if hasattr(router.index, 'add'):
#                         router.index.add(embeddings)
#                     print("Successfully added embeddings to index")
#                 except Exception as e:
#                     print(f"Could not add to index: {e}")
                
#         return router, True
#     except Exception as e:
#         print(f"Method 1 failed: {e}")
#         return None, False

# # Method 2: Manual similarity-based routing
# class ManualRouter:
#     def __init__(self, routes, encoder, threshold=0.3):
#         self.routes = routes
#         self.encoder = encoder
#         self.threshold = threshold
        
#         # Pre-compute embeddings for all utterances
#         self.route_embeddings = {}
#         print("Pre-computing embeddings for all routes...")
        
#         for route in routes:
#             embeddings = encoder(route.utterances)
#             self.route_embeddings[route.name] = {
#                 'embeddings': np.array(embeddings),
#                 'utterances': route.utterances
#             }
#         print("Embeddings pre-computed successfully")
    
#     def __call__(self, query):
#         query_embedding = np.array(self.encoder([query]))
        
#         best_route = None
#         best_score = 0
        
#         for route_name, route_data in self.route_embeddings.items():
#             # Calculate similarities with all utterances in this route
#             similarities = cosine_similarity(query_embedding, route_data['embeddings'])[0]
#             max_similarity = np.max(similarities)
            
#             if max_similarity > best_score and max_similarity >= self.threshold:
#                 best_score = max_similarity
#                 best_route = route_name
        
#         if best_route:
#             # Create a simple result object
#             class RouteResult:
#                 def __init__(self, name, score):
#                     self.name = name
#                     self.score = score
#             return RouteResult(best_route, best_score)
        
#         return None

# def test_router(router, router_name):
#     print(f"\n=== Testing {router_name} ===")
    
#     queries = [
#         "What is your policy on defective products?",
#         "Pink Puma shoes in price range 5000 to 10000",
#         "How do I return a damaged item?",
#         "Find shoes under 8000 rupees",
#         "What credit cards do you accept?",
#         "Show me all recent orders"
#     ]
    
#     for query in queries:
#         try:
#             result = router(query)
#             print(f"results:{result}")
#             if result:
#                 score = getattr(result, 'score', 'N/A')
#                 print(f"'{query}' -> {result.name} (score: {score:.3f})")
#             else:
#                 print(f"'{query}' -> No match")
#         except Exception as e:
#             print(f"'{query}' -> Error: {e}")

# if __name__ == "__main__":
#     print("Trying different router initialization methods...")
    
#     # Try Method 1: Standard SemanticRouter with manual index init
#     router1, success = create_router_method1()
#     if success and router1:
#         test_router(router1, "Standard SemanticRouter")
    
#     # Try Method 2: Manual router
#     print(f"\n{'='*50}")
#     print("Trying Manual Router (fallback method)...")
#     try:
#         manual_router = ManualRouter(routes, encoder, threshold=0.2)
#         test_router(manual_router, "Manual Router")
#     except Exception as e:
#         print(f"Manual router failed: {e}")
    
#     # Debug: Test encoder directly
#     print(f"\n{'='*50}")
#     print("=== Encoder Debug ===")
#     try:
#         test_queries = ["test query", "another test"]
#         embeddings = encoder(test_queries)
#         print(f"Encoder output type: {type(embeddings)}")
#         print(f"Number of embeddings: {len(embeddings)}")
#         if embeddings:
#             print(f"Embedding dimension: {len(embeddings[0])}")
#             print("Encoder is working correctly")
#     except Exception as e:
#         print(f"Encoder test failed: {e}")







from semantic_router import Route, SemanticRouter
from semantic_router.encoders import HuggingFaceEncoder
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

# Initialize encoder
encoder = HuggingFaceEncoder(
    name="sentence-transformers/all-MiniLM-L6-v2"
)

# Create routes
faq = Route(
    name='faq',
    utterances=[
        "What is the return policy of the products?",
        "Do I get discount with the HDFC credit card?",
        "How can I track my order?",
        "What payment methods are accepted?",
        "How long does it take to process a refund?",
        "What is your policy on defective products?",
        # "return policy",
        # "refund policy",
        # "defective items",
        # "damaged products",
        # "policy on defective",
        # "defective product policy"
    ]
)

sql = Route(
    name='sql',
    utterances=[
        "Show me all orders in the last 7 days",
        "List the products with price > 1000",
        "Get top 10 selling items",
        "Retrieve customer details by ID",
        "What is the total revenue for August?",
        "Pink Puma shoes in price range 5000 to 10000",
        # "show products",
        # "find items",
        # "search shoes",
        # "price range",
        # "product search",
        # "filter by price",
        # "shoes under 10000",
        # "products between price",
        # "Puma shoes price range",
        # "shoes 5000 to 10000"
    ]
)

talk = Route(
    name='talk',
    utterances=[
        "How are you?"
        "What is your name?"
        "Are you a robot?"
        "What are you?"
        "What do you do?"
    ]
)

routes = [faq, sql, talk]


# Method 2: Manual similarity-based routing
class ManualRouter:
    def __init__(self, routes, encoder, threshold=0.3):
        self.routes = routes
        self.encoder = encoder
        self.threshold = threshold
        
        # Pre-compute embeddings for all utterances
        self.route_embeddings = {}
        print("Pre-computing embeddings for all routes...")
        
        for route in routes:
            embeddings = encoder(route.utterances)
            self.route_embeddings[route.name] = {
                'embeddings': np.array(embeddings),
                'utterances': route.utterances
            }
        print("Embeddings pre-computed successfully")
    
    def __call__(self, query):
        query_embedding = np.array(self.encoder([query]))
        
        best_route = None
        best_score = 0
        
        for route_name, route_data in self.route_embeddings.items():
            # Calculate similarities with all utterances in this route
            similarities = cosine_similarity(query_embedding, route_data['embeddings'])[0]
            max_similarity = np.max(similarities)
            
            if max_similarity > best_score and max_similarity >= self.threshold:
                best_score = max_similarity
                best_route = route_name
        
        if best_route:
            # Create a simple result object
            class RouteResult:
                def __init__(self, name, score):
                    self.name = name
                    self.score = score
            return RouteResult(best_route, best_score)
        
        return None

# def test_router(router, router_name):
#     print(f"\n=== Testing {router_name} ===")
    
#     queries = [
#         "What is your policy on defective products?",
#         "Pink Puma shoes in price range 5000 to 10000",
#         "How do I return a damaged item?",
#         "Find shoes under 8000 rupees",
#         "What credit cards do you accept?",
#         "Show me all recent orders"
#     ]
    
#     for query in queries:
#         try:
#             result = router(query)
#             print(f"results:{result}")
#             if result:
#                 score = getattr(result, 'score', 'N/A')
#                 print(f"'{query}' -> {result.name} (score: {score:.3f})")
#             else:
#                 print(f"'{query}' -> No match")
#         except Exception as e:
#             print(f"'{query}' -> Error: {e}")

def check_similarity(router, router_name, test_queries):
    try:
        result = router(test_queries)
        print(f"results:{result}")
        if result:
            score = getattr(result, 'score', 'N/A')
            print(f"'{test_queries}' -> {result.name} (score: {score:.3f})")
            return result.name
        else:
            print(f"'{test_queries}' -> No match")
            return None
    except Exception as e:
            print(f"'{test_queries}' -> Error: {e}")
            return None
    
def generate_test_query(test_questions):
    try:
        manual_router = ManualRouter(routes, encoder, threshold=0.2)  
        test_result = check_similarity(manual_router, "Manual Router", test_questions)
        print(f"Test question result: {test_result}")
        return test_result
    
    except Exception as e:
        print(f"Similarity check failed: {e}")
        return None

if __name__ == "__main__":
    test_questions = "What is your return policy on defective products?"
    result = generate_test_query(test_questions)
    # try:
    #     manual_router = ManualRouter(routes, encoder, threshold=0.2)
    #     test_router(manual_router, "Manual Router")
    # except Exception as e:
    #     print(f"Manual router failed: {e}")


    
    
    