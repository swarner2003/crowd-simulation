from vedo import *
import time

class person_simulation:
    def __init__(self, list_of_people, target_location):
        self.list_of_people = list_of_people
        self.target_location = target_location

    def cost(self, person_pos, col_list, col_person):
        gat = np.linalg.norm(person_pos - self.target_location)

        fR = 0
        for col_group in col_list:
            o = col_group[1]

            d = np.linalg.norm(person_pos - o)
            R = col_group[0]

            if ((0 < d) and d <= R):
                fR += np.log(R/d)

        fRp = 0

        for cPerson in col_person:
            o = cPerson.pos()[:2]

            d = np.linalg.norm(person_pos - o)
            R = .75

            if ((0 < d) and d <= R):
                fRp += np.log(R/d)

        #print(f"gat: {gat} fR: {fR} fRp: {fRp}")

        return gat + 10*fR + 10*fRp

    def gradient(self, person, collist, col_person):
        add_factor = 20
        current_pos = person.pos()[:2]

        g_x = ((self.cost(current_pos + np.array([.5, 0]), collist, col_person)) - (self.cost(current_pos - np.array([.5, 0]), collist, col_person)))/add_factor
        g_y = ((self.cost(current_pos + np.array([0, .5]), collist, col_person)) - (self.cost(current_pos - np.array([0, .5]), collist, col_person)))/add_factor

        return [g_x, g_y]



    def update_move(self, collist):
        pop_list = []

        for i in range(len(self.list_of_people)):
            grad_pos = self.gradient(self.list_of_people[i], collist, self.list_of_people[:i] + self.list_of_people[i+1:len(self.list_of_people)])
            grad_pos.append(0)

            update_pos = self.list_of_people[i].pos() - grad_pos

            if (np.linalg.norm(update_pos[:2] - self.target_location) <= .75):
                pop_list.append(i)

            self.list_of_people[i].pos(update_pos)

        for popa in pop_list:
            self.list_of_people.pop(popa)

axes = Axes(xrange=(0,50), yrange=(0,50), zrange=(0,50))
plotter = Plotter(interactive=False)

person = Sphere(r=.5).pos(27, 16, 5)
person1 = Sphere(r=.5).pos(28, 16, 5)
person2 = Sphere(r=.5).pos(29, 16, 5)
person3 = Sphere(r=.5).pos(30, 16, 5)
person4 = Sphere(r=.5).pos(48, 8, 5)
person5 = Sphere(r=.5).pos(48, 7, 5)
person6 = Sphere(r=.5).pos(48, 6, 5)
person7 = Sphere(r=.5).pos(48, 5, 5)

target = Sphere(r=2).pos(2.5, 5, 5).color("blue")
floor = Plane(s= [50, 50]).pos(25, 25, 3).color("black")

wall_rect = Rectangle(p1=(0,10,10), p2=(25,12,10)).color("white")
wall_rect2 = Rectangle(p1=(33,10,10), p2=(50,12,10)).color("white")
wall_rect3 = Rectangle(p1=(22,10,10), p2=(25,50,10)).color("white")
wall_rect4 = Rectangle(p1=(33,10,10), p2=(36,50,10)).color("white")


col_list = [[2, np.array([0,11])],
            [2, np.array([2,11])],
            [2, np.array([4,11])],
            [2, np.array([6,11])],
            [2, np.array([8,11])],
            [2, np.array([10,11])],
            [2, np.array([12,11])],
            [2, np.array([14,11])],
            [2, np.array([16,11])],
            [2, np.array([18,11])],
            [2, np.array([20,11])],
            [2, np.array([22,11])],
            [2, np.array([24,11])],
            [2, np.array([24,13])],
            [2, np.array([24,15])],
            [2, np.array([24,17])],
            [2, np.array([24,19])],
            [2, np.array([24,21])],
            [2, np.array([24,23])],
            [2, np.array([24,25])],
            [2, np.array([24,27])],
            [2, np.array([24,29])],
            [2, np.array([24,31])],
            [2, np.array([24,33])],  
            [2, np.array([34,13])],
            [2, np.array([34,15])],
            [2, np.array([34,17])],
            [2, np.array([34,19])],
            [2, np.array([34,21])],
            [2, np.array([34,23])],
            [2, np.array([34,25])],
            [2, np.array([34,27])],
            [2, np.array([34,29])],
            [2, np.array([34,31])],
            [2, np.array([34,33])],
            [2, np.array([34,11])],
            [2, np.array([36,11])],
            [2, np.array([38,11])],
            [2, np.array([40,11])],
            [2, np.array([42,11])],
            [2, np.array([44,11])],
            [2, np.array([46,11])],
            [2, np.array([48,11])],
            [2, np.array([50,11])],]

person_list = person_simulation([person, person1, person2, person3, person4, person5, person6, person7], target.pos()[:2])

plotter.show(person_list.list_of_people, target, wall_rect, wall_rect2, wall_rect3, wall_rect4, floor, axes)

while(person_list.list_of_people):
    person_list.update_move(col_list)

    #print(person_list.list_of_people)

    plotter.render()