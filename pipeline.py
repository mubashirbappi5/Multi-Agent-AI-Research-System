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


 #  scrabe agent working 
    print("----------------------------------------")
    print("step-2: Reader agent is scrabing top info...")
    print("="*50)

    reader_agent = buld_reader_agent()
    reader_result = reader_agent.invoke({
        "messages":[
            (
                f"Based on this folloing search result about {topic}",
                f"pick the most relevent url and scrabe it for deeper content.\n\n"
                f"Search result:{state["search_result"][:800]}"

            )
        ]}
    )
    state['scrabe_content']=reader_result['messages'][-1].content
    print("\n Scrabe result:",state["scrabe_content"])


    # writer chain
    print("----------------------------------------")
    print("step-3: Writer is drafting report...")
    print("="*50)

    resarch_combined =(
        f"Search Result:\n{state['search_result']}\n\n"
        f"Detailed scraped content:\n{state['scrabe_content']}"
    )
    state['report']=writer_chain.invoke({
        "research":topic,
        "research":resarch_combined
    })
    print("\n Final Report\n",state['report'])


    #critic report
    print("----------------------------------------")
    print("step-4: critic is reviewing...")
    print("="*50)

    state['Feedback']=writer_chain.invoke({
           "report":state["report"]
        })
    print("\n Critic Report\n",state['Feedback'])

    return state




