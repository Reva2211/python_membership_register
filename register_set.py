print("----welcome to club membership register ----")
club={
 1:('social',{'shinshu','jelly','fishy','minister'}),
 2:('coding',{'kiyo','aish','rey','king','fishy'}),
 3:('sports',{'leo','ziyo','jelly','queen'})
}
while True:
    print("\n Menu\n")
    print("1.add members")
    print("2.remove members")
    print("3.person in more than one club")
    print("4.person in only one club")
    print("5. exit")
    choice=int(input("Enter your choice:"))
    if choice==1:
        club_id=int(input("Enter club id:"))
        club_name= club[club_id][0]
        club_members=club[club_id][1]
        print("the club name is ",club_name)
        members=input("do you want to add members into this club?yes or no?")
        if members=="yes":
               members_name=input("Enter members name:")
               club_members.add(members_name)
               print(club_members)
    elif choice==2:
        club_id=int(input("Enter club id:"))
        club_name= club[club_id][0]
        club_members=club[club_id][1]
        print("the club name is ",club_name)
        members=input("do you want to remove members from this club?yes or no?")
        if members=="yes":
            members_name=input("Enter members name:")
            club_members.remove(members_name)
        print(club_members)
    elif choice==3:
        club_id1=int(input("Enter club id:"))
        club_id2=int(input("Enter club id:"))
        club_name1= club[club_id1][0]
        club1=club_name1
        print("the club name is ",club1)
        club_members1=club[club_id1][1]
        club_name2= club[club_id2][0]
        club2=club_name2
        club_members2=club[club_id2][1]
        print("the club name is ",club2)
        members=club_members1.intersection(club_members2)
        print("the person who is/are on more than 1 club members is ",members)
    elif choice==4:
        club_id1 = int(input("Enter club id:"))
        club_id2 = int(input("Enter club id:"))
        club_name1 = club[club_id1][0]
        club1 = club_name1
        print("the club name is ", club1)
        club_members1 = club[club_id1][1]
        club_name2 = club[club_id2][0]
        club2 = club_name2
        club_members2 = club[club_id2][1]
        print("the club name is ", club2)
        members = club_members1.symmetric_difference((club_members2))
        print("the person who is/are on only 1 club  is ", members)
    else:
        print("welcome again!")


