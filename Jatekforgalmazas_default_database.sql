CREATE DATABASE Jatekforgalmazas;
USE Jatekforgalmazas;

--Letrehozzuk a markak tablat
CREATE TABLE Markak (
    MarkaID INT PRIMARY KEY NOT NULL,
    Nev VARCHAR(100),
    AlapitasiDatum DATE,
);

/*
Letrehozzuk a termek tablat
*/
CREATE TABLE Termek (
    TermekID INT PRIMARY KEY,
    Nev VARCHAR(100),
    MarkaID INT FOREIGN KEY REFERENCES Markak (MarkaID),
    Tomeg FLOAT,
    GyartasiIdo DATETIME,
);

CREATE TABLE Uzletek (
    UzletID INT PRIMARY KEY,
    Nev VARCHAR(20),
);

CREATE TABLE TermekUzletben (
    TermekID INT FOREIGN KEY REFERENCES Termek (TermekID),
    UzletID INT FOREIGN KEY REFERENCES Uzletek (UzletID),
    TUID INT PRIMARY KEY,
);

CREATE INDEX myIndex ON Uzletek(Nev, UzletID);

INSERT INTO Markak (MarkaID, Nev, AlapitasiDatum) VALUES (1, 'Lego', '1932-08-10');
INSERT INTO Markak (MarkaID, Nev, AlapitasiDatum) VALUES (2, 'Playdoh', '1956-01-01');
INSERT INTO Markak (MarkaID, Nev, AlapitasiDatum) VALUES (3, 'Hasbro', '1923-01-01');
INSERT INTO Markak (MarkaID, Nev, AlapitasiDatum) VALUES (4, 'Mattel', '1945-01-01');
INSERT INTO Markak (MarkaID, Nev, AlapitasiDatum) VALUES (5, 'Hot Wheels', '1968-01-01');
                  
INSERT INTO Termek (TermekID, Nev, MarkaID, Tomeg, GyartasiIdo) VALUES (1, 'Lego Set 1', 1, 1.2, '2023-01-01 10:00:00');
INSERT INTO Termek (TermekID, Nev, MarkaID, Tomeg, GyartasiIdo) VALUES (2, 'Playdoh Set 1', 2, 0.5, '2023-01-02 11:00:00');
INSERT INTO Termek (TermekID, Nev, MarkaID, Tomeg, GyartasiIdo) VALUES (3, 'Hasbro Game 1', 3, 2.3, '2023-01-03 12:00:00');
INSERT INTO Termek (TermekID, Nev, MarkaID, Tomeg, GyartasiIdo) VALUES (4, 'Mattel Doll 1', 4, 0.7, '2023-01-04 13:00:00');
INSERT INTO Termek (TermekID, Nev, MarkaID, Tomeg, GyartasiIdo) VALUES (5, 'Hot Wheels Car 1', 5, 0.1, '2023-01-05 14:00:00');
INSERT INTO Termek (TermekID, Nev, MarkaID, Tomeg, GyartasiIdo) VALUES (6, 'Lego Set 2', 1, 1.3, '2023-01-06 15:00:00');
INSERT INTO Termek (TermekID, Nev, MarkaID, Tomeg, GyartasiIdo) VALUES (7, 'Playdoh Set 2', 2, 0.6, '2023-01-07 16:00:00');
INSERT INTO Termek (TermekID, Nev, MarkaID, Tomeg, GyartasiIdo) VALUES (8, 'Hasbro Game 2', 3, 2.5, '2023-01-08 17:00:00');
INSERT INTO Termek (TermekID, Nev, MarkaID, Tomeg, GyartasiIdo) VALUES (9, 'Mattel Doll 2', 4, 0.8, '2023-01-09 18:00:00');
INSERT INTO Termek (TermekID, Nev, MarkaID, Tomeg, GyartasiIdo) VALUES (10, 'Hot Wheels Car 2', 5, 0.2, '2023-01-10 19:00:00');

INSERT INTO Uzletek (UzletID, Nev) VALUES (1, 'Toy Store 1');
INSERT INTO Uzletek (UzletID, Nev) VALUES (2, 'Toy Store 2');
INSERT INTO Uzletek (UzletID, Nev) VALUES (3, 'Toy Store 3');
INSERT INTO Uzletek (UzletID, Nev) VALUES (4, 'Toy Store 4');
INSERT INTO Uzletek (UzletID, Nev) VALUES (5, 'Toy Store 5');

INSERT INTO TermekUzletben (TermekID, UzletID, TUID) VALUES (1, 1, 1);
INSERT INTO TermekUzletben (TermekID, UzletID, TUID) VALUES (2, 2, 2);
INSERT INTO TermekUzletben (TermekID, UzletID, TUID) VALUES (3, 3, 3);
INSERT INTO TermekUzletben (TermekID, UzletID, TUID) VALUES (4, 4, 4);
INSERT INTO TermekUzletben (TermekID, UzletID, TUID) VALUES (5, 5, 5);
INSERT INTO TermekUzletben (TermekID, UzletID, TUID) VALUES (6, 1, 6);
INSERT INTO TermekUzletben (TermekID, UzletID, TUID) VALUES (7, 2, 7);
INSERT INTO TermekUzletben (TermekID, UzletID, TUID) VALUES (8, 3, 8);
INSERT INTO TermekUzletben (TermekID, UzletID, TUID) VALUES (9, 4, 9);
INSERT INTO TermekUzletben (TermekID, UzletID, TUID) VALUES (10, 5, 10);
--DROP DATABASE Jatekforgalmazas;

