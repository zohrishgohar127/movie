def add_m_to_file(movie_id, movie_obj):
    try:
        existing_ids = []
        with open("upload_file.txt", "r") as f:
            print("file opening")
            for line in f:
                if line.strip() == "":
                    continue
                exist_id = int(line.strip().split(",")[0])
                existing_ids.append(exist_id)
        print("movie id and existing ids",movie_id,existing_ids)
        if movie_id in existing_ids:
            print("id already exist")
            return False
        else:
            print("not existing")
            line = (f"{movie_id},{movie_obj.title},{movie_obj.total_seats},{movie_obj.oscar_nominated},{movie_obj.production_house},{movie_obj.actors},{movie_obj.release_year}\n")
            print(existing_ids)
            with open("upload_file.txt", "a") as file:
                print("writing in file")
                file.write(line)
            
            return True
    except FileNotFoundError:
        pass
    
# with open("upload_file.txt", "w") as f:
#     pass 

def update_actors_in_file(movie_id, new_actors_list):
    with open("upload_file.txt", "r") as f:
        lines = f.readlines()

    new_lines = []
    for line in lines:
        if line.strip() == "":
            continue
        parts = line.strip().split(",", 6)  
        exist_id = int(parts[0])
        if exist_id == movie_id:
            parts[5] = str(new_actors_list)  
            line = ",".join(parts) + "\n"
        new_lines.append(line)

    with open("upload_file.txt", "w") as f:
        f.writelines(new_lines)
