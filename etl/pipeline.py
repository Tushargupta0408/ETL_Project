from etl.api_load import Load
from etl.transfrom import Transform

def validate(df):
    assert not df.empty
    #assert "marks" in df.columns

class Pipeline:
    def run(self):
        api = Load()
        transformer = Transform()

        raw = api.API_LOAD()
        clean = transformer.Transformer(raw)

        validate(clean)

        print(clean)
