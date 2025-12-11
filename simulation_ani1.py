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

person = Sphere(r=.5).pos(2, 2, 5)
person1 = Sphere(r=.5).pos(5, 5, 5)
person2 = Sphere(r=.5).pos(7, 3, 5)
person3 = Sphere(r=.5).pos(4, 2, 5)
person4 = Sphere(r=.5).pos(4, 10, 5)
person5 = Sphere(r=.5).pos(43, 2, 5)
person6 = Sphere(r=.5).pos(40, 2, 5)
person7 = Sphere(r=.5).pos(45, 5, 5)
person8 = Sphere(r=.5).pos(39, 12, 5)
person9 = Sphere(r=.5).pos(44, 8, 5)
person10 = Sphere(r=.5).pos(21, 2, 5)
person11 = Sphere(r=.5).pos(28, 2, 5)
 
target = Sphere(r=2).pos(23, 35, 5).color("blue")
floor = Plane(s= [50, 50]).pos(25, 25, 3).color("black")

wall_rect = Rectangle(p1=(0,20,0), p2=(20,25,30)).color("white")
wall_rect2 = Rectangle(p1=(25,20,0), p2=(45,25,30)).color("white")
wall_cylinder = Cylinder(r=3).pos(23.5, 15.5, 5).color("purple")

col_list = [[4, np.array([0,22.5])],
            [4, np.array([4,22.5])],
            [4, np.array([8,22.5])],
            [4, np.array([12,22.5])],
            [4, np.array([16,22.5])],
            [4, np.array([17.5,22.5])],
            [4, np.array([29.5,22.5])],
            [4, np.array([31.5,22.5])],
            [4, np.array([35.5,22.5])],
            [4, np.array([39.5,22.5])],
            [4, np.array([43.5,22.5])],
            [4, np.array([47.5,22.5])],
            [3.5, np.array([23.5, 15.5])]]

person_list = person_simulation([person, person1, person2, person3, person4, person5, person6, person7, person8, person9, person10, person11], target.pos()[:2])

plotter.show(person_list.list_of_people, target, wall_rect, wall_rect2, wall_cylinder, floor, axes)

while(person_list.list_of_people):
    person_list.update_move(col_list)

    #print(person_list.list_of_people)

    plotter.render()