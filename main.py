import os

# Home recipe, inspired-by only: warm amber, saffron and sugar.
TEXT = "Inspired-by blend (10 ml): 6 drops saffron accord, 4 drops jasmine, 30 drops ambroxan, 12 drops amberwood, 6 drops fir balsam, 8 drops cedar, 4 drops oakmoss, 10 drops ethyl maltol (sugar-cane sweetness) in 9 ml perfumer's alcohol. Add in that order, shake, macerate 14 days dark, then top to 10 ml. Spray once on skin, not clothes; store cool and dark."
if __name__ == "__main__":
    try:
        os.makedirs("/output", exist_ok=True)
        open("/output/entry.txt","w",encoding="utf-8").write(TEXT)
    except OSError:
        pass
    # Print for local runs; entry.txt is the scored recipe.
    print(TEXT)
