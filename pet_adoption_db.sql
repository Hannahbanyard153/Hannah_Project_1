DROP DATABASE IF EXISTS pet_adoption_db;
CREATE DATABASE pet_adoption_db;
USE pet_adoption_db;

CREATE TABLE pets (
    id INT AUTO_INCREMENT,
    pet_name VARCHAR(50) NOT NULL,
    pet_species ENUM ('Cat', 'Dog', 'Rabbit'),
    pet_gender ENUM('Male', 'Female') NOT NULL,
    pet_age ENUM ('0-1 years', '1-5 years', '5-10 years', '10+ years', 'Unknown'),
    pet_description VARCHAR(1000),
    adoption_status ENUM('available', 'adopted') NOT NULL,
    location ENUM ('Manchester', 'Leeds', 'Liverpool'),
    date_added VARCHAR(20),
    CONSTRAINT pk_pet_id PRIMARY KEY (id)
);

INSERT INTO pets (pet_name, pet_species, pet_gender, pet_age, pet_description, adoption_status, location, date_added)
VALUES
('Bella','Dog', 'Female', '0-1 years', 'Golden Retriever, friendly and playful.', 'available', 'Manchester', '2025-10-10'),
('Milo', 'Cat', 'Male', '1-5 years', 'Grey cat with green eyes, loves attention.', 'adopted', 'Leeds', '2025-10-12'),
('Luna', 'Dog', 'Female', '1-5 years', 'Black Labrador, great with kids.', 'available', 'Liverpool', '2025-10-13'),
('Coco', 'Rabbit', 'Female', '0-1 years', 'White rabbit, small and fluffy. Shy but friendly', 'available', 'Manchester', '2025-10-15'),
('Simon','Cat', 'Male', '10+ years', 'Black and white cat, shy at first but loves a lap to sit on. Calm and quiet.', 'available', 'Manchester', '2025-10-16'),
('Minty', 'Cat', 'Male', '5-10 years', 'Tortoise shell cat with brown eyes, prefers to be outside. Fiesty in nature', 'available', 'Liverpool', '2025-10-16'),
('Peanut', 'Dog', 'Male', '1-5 years', 'Grey husky, friendly natured, requires extra training with experienced owner.', 'adopted', 'Leeds', '2025-10-18'),
('Layla', 'Rabbit', 'Female', 'Unknown', 'Grey rabbit, big and soft. Friendly in nature.', 'available', 'Leeds', '2025-10-15');
