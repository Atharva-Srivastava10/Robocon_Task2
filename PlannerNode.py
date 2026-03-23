import sys

from MapNode import MapNode

class PlannerNode:
    def __init__(self):
        self.current_obj=MapNode()
        
        # Since we know that the first step the bot will take will be down, we can simply do it here
        self.current_obj.direction_callback("down")  # example 1
        self.wall_callback()

    def wall_callback(self):

        def get_valid_moves(cell):
            moves=[]
            if not (cell & 8): moves.append(0)
            if not (cell & 1): moves.append(1)
            if not (cell & 4): moves.append(2)
            if not (cell & 2): moves.append(3)
            return moves
        
        def dir_to_str(d):
            dir= ["up","down","left","right"]
            return dir[d]
        
        def opposite(d):
            return [1,0,3,2][d]

        dx= [-1,1,0,0]
        dy= [0,0,-1,1]
        visited =[]
        path =[]
        found = [False]
        goal =self.current_obj._MapNode__map.end

        def dfs(x,y):

            visited.append((x,y))
            cell  = self.current_obj.walls.array[x][y]
            moves= get_valid_moves(cell)

            print("At: ",(x,y),"Moves: ",moves)
            
            if (x,y)==goal:
                print("GOAL REACHED!")
                found[0]=True
                return

            for d in moves:
                nx = x+dx[d]
                ny = y+dy[d]

                if (nx, ny) not in visited:

                    old_pos = self.current_obj.current
                    self.current_obj.direction_callback(dir_to_str(d))
                    new_pos = self.current_obj.current

                    if new_pos != old_pos:
                        path.append(d)
                        dfs(nx, ny)

                        if found[0]:
                            return
                        path.pop()
                        self.current_obj.direction_callback(dir_to_str(opposite(d)))

        x,y = self.current_obj.current
        dfs(x,y)
        print("Final Path (directions):", path)

        

if __name__ == '__main__':
    start_obj=PlannerNode()
    start_obj.current_obj.print_root.mainloop()

