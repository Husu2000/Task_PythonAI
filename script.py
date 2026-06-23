import openpyxl
import pandas as pd
df=pd.read_csv('CityInformation.csv')
# Bütün sütunların görünməsi üçün
pd.set_option('display.max_columns', None)

# Bütün sətirlərin görünməsi üçün (Əgər fayl həddindən artıq böyükdürsə, ekrana sığmaya bilər)
pd.set_option('display.max_rows', None)

# Setirlərin sağa doğru qırılıb alt-alta düşməməsi, geniş görünməsi üçün
pd.set_option('display.width', 1000)


# ***************           Task 1        *******************
# print(df.head(5))
# print(df.tail(3))
# print(df.sample(3))
#2 ci indeksdeki Yasamal dollarla verilib,1 ci indeksdeki evin qiy,eti cox asagidir diger evlere nisbeten,
#0 ci indeksdeki evin qiymeti ortalama ustunde dir seher merkezine yaxin olmayan bir evin qiymeti bu qeder olmagi normal deyil ve outlier var demekdir.

# ***************           Task 2        *******************
# print(df.info())
#Hec bir sutunda bos deyer yoxdur Setrler:0-int,1-int,2-str,3-float,4-int,5-int,6-int,7-int,8-int,9-float,10-str

# ***************           Task 3        *******************
# print(df.describe())
#Xeyir stabil deyil burda gorurukki mean yersiz sekilde mediandan goze carpan derecede boyukdur.Hem area_m2 de hem price_azn de
#Netice olaraq gorurukki price simmetrik deyil

# ***************           Task 4        *******************
# print("evveki tip:")
# print(df.dtypes)
#Price string deyil cevirmeye ehtiyac yoxdur
# ***************           Task 5        *******************
# print(df.sort_values(by=['Price_AZN'], ascending=False).head(10))
# ***************           Task 6        *******************
# print(df["District"].value_counts())
#xetai sahesinde 1 ev var
# ***************           Task 7        *******************
# print(df["Rooms"].value_counts().sort_index())
# Demey olar bir birine yaxindir 1 otaqlilar 4 ededdir
# ***************           Task 8        *******************
# print(df["Price_AZN"].median())
# print(df["Price_AZN"].mean())
#Mean 197 min median ise 12 mindir outlierin ferqi bundadir ki bir eded yuksek ev qiymeti avtomatik evin qiymetini qaldirir ve basqa biri ev satmaq istedikde evlerin qiymeti uçuq vəziyyətdə olur
# ***************           Task 9         *******************
# print(df['Rooms'].mode()[0])
# print(df['Price_AZN'].var()) ###Suali basa dusmedim
# print(df['Price_AZN'].std())
# ***************           Task 10        *******************
# filtered_df = df[(df['Rooms'] >= 3) & (df['Area_m2'] >= 100)]
# print("Böyük evlerin ƏO-su:", filtered_df['Price_AZN'].mean())
# print(filtered_df)
# ***************           Task 11        *******************
# Rayonlar üzrə statistika
# district_stats = df.groupby("District")["Price_AZN"].agg(["mean", "median", "count"])
# print(district_stats)
# ***************           Task 12        *******************
#?
# ***************           Task 13        *******************
#?
# ***************           Task 14        *******************

# ***************           Task 15        *******************
# print(df.groupby("Rooms")["Price_AZN"].median())
# ***************           Task 16        *******************
# df['ppm'] = df.apply(lambda row: row['Price_AZN'] / row['Area_m2'] if row['Area_m2'] > 0 and pd.notnull(row['Area_m2']) else 0, axis=1)
#
# print(df.sort_values(by='ppm', ascending=False).head(10))
#One cixan evler sebayil erazisinde olan evlerdi

# ***************           Task 17        *******************
#region_map = {
#     "Sabayil": "Prime",
#     "Yasamal": "Central", "Nizami": "Central", "Nasimi": "Central", "Nerimanov": "Central",
#     "Khatai": "Outer", "Binagadi": "Outer"
# }
#
# df['region'] = df['District'].map(region_map)
# print(df.groupby("region")["Price_AZN"].median())
# ***************           Task 18        *******************
# Qiyməti boş (NaN) olan sətirləri tapmaq
# bos_setirler = df[df['Price_AZN'].isna()]
# print(bos_setirler)#Bos setirler yoxdu
# ***************           Task 19        *******************
# ***************           Task 20        *******************
# df['ppm']=df['Price_AZN'] / df+['Area_m2']
# print("Datanın Ölçüsü:", df.shape)
# print("Boşluqların sayı:\n", df.isna().sum())
# print("Ümumi Statistik Göstəricilər:\n", df.describe())
# print("Hansı rayondan neçə ev var:\n", df['District'].value_counts())
# print("Ən baha 5 kvadratmetr qiyməti:\n", df.sort_values(by='ppm',ascending=False).head(5))










