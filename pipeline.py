from agents import build_search_agent , buld_reader_agent,writer_chain,critic_chain

def run_resarch_pipeline(topic:str)->dict:
    state={}

    # search agent working 
    print("----------------------------------------")
    print("step-1: search agent is working...")
    print("="*50)


    search_agent = build_search_agent()
    search_result = search_agent.invoke({
        "messages":[("User",f"find recent, reliable and detailed  information about:{topic}")]
    })
    state['search_result']=search_result['messages'][-1].content
    print("\n Search result:",state["search_result"])