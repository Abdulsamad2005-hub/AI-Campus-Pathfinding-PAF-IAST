# AI Campus Pathfinding & Smart Route Optimizer - Streamlit App (Prototype)
# Run: streamlit run app.py
import streamlit as st
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
import heapq, time
from campus_map import build_campus, PLACES, ROWS, COLS

grid, buildings = build_campus()
COLORS = {0:"#c98a5e",1:"#f2e6c9",2:"#b7ddb0",3:"#f7c873",5:"#d9a0c0",9:"#7ec8e3"}

def search(start, goal, algo="A*"):
    def h(a): return abs(a[0]-goal[0])+abs(a[1]-goal[1]) if algo=="A*" else 0
    open_list=[(h(start),0,start)]; came={start:None}; cost={start:0}; explored=[]
    while open_list:
        _,g,cur=heapq.heappop(open_list); explored.append(cur)
        if cur==goal: break
        for dr,dc in [(-1,0),(1,0),(0,-1),(0,1)]:
            nb=(cur[0]+dr,cur[1]+dc)
            if 0<=nb[0]<ROWS and 0<=nb[1]<COLS and grid[nb] not in (0,9):
                new=g+int(grid[nb])
                if nb not in cost or new<cost[nb]:
                    cost[nb]=new; came[nb]=cur
                    heapq.heappush(open_list,(new+h(nb),new,nb))
    path,cur=[],goal
    while cur is not None:
        path.append(cur); cur=came.get(cur)
    return path[::-1], cost.get(goal,0), explored

def draw(path=None, explored=None, start=None, goal=None):
    fig,ax=plt.subplots(figsize=(12,8.5))
    ax.set_xlim(0,COLS); ax.set_ylim(ROWS,0); ax.set_aspect("equal"); ax.axis("off")
    for r in range(ROWS):
        for c in range(COLS):
            ax.add_patch(Rectangle((c,r),1,1,facecolor=COLORS[int(grid[r,c])],edgecolor="none"))
    for name,(r1,c1,r2,c2) in buildings.items():
        ax.add_patch(Rectangle((c1,r1),c2-c1+1,r2-r1+1,facecolor="#b5651d",edgecolor="#7a3f10"))
        ax.text((c1+c2+1)/2,(r1+r2+1)/2,name.replace(" ","\n"),ha="center",va="center",fontsize=6,color="white",weight="bold")
    ax.text(22,9,"Mang Dam\nLake",ha="center",va="center",fontsize=9,color="#0b4f6c",weight="bold")
    if explored:
        ax.scatter([c+0.5 for r,c in explored],[r+0.5 for r,c in explored],s=25,color="#4361ee",alpha=0.35)
    if path:
        ax.plot([c+0.5 for r,c in path],[r+0.5 for r,c in path],color="#d90429",lw=3.5)
    if start: ax.plot(start[1]+0.5,start[0]+0.5,"o",color="green",ms=12)
    if goal: ax.plot(goal[1]+0.5,goal[0]+0.5,"*",color="#d90429",ms=20)
    ax.set_title("PAF-IAST Campus - AI Campus Pathfinding (Prototype)",weight="bold")
    return fig

st.title("AI Campus Pathfinding & Smart Route Optimizer")
st.caption("PAF-IAST Mang, Haripur - Prototype, updates in progress")
start_name=st.selectbox("From", list(PLACES.keys()), index=0)
goal_name=st.selectbox("To", list(PLACES.keys()), index=6)
algo=st.radio("Algorithm", ["A*","BFS"], horizontal=True)
animate=st.checkbox("Show search animation", value=True)
if st.button("Find Best Route"):
    start,goal=PLACES[start_name],PLACES[goal_name]
    path,total,explored=search(start,goal,algo)
    slot=st.empty()
    if animate:
        step=max(1,len(explored)//25)
        for i in range(0,len(explored),step):
            slot.pyplot(draw(explored=explored[:i],start=start,goal=goal)); time.sleep(0.05)
    slot.pyplot(draw(path,explored,start,goal))
    st.success(f"Best route {start_name} -> {goal_name}: total cost {total}, path cells {len(path)}, cells explored {len(explored)}")
else:
    st.pyplot(draw())
