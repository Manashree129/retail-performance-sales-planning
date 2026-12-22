"""Create independently checked sales reports and a 15-day baseline forecast test."""
from pathlib import Path
import json
import pandas as pd

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"analysis"
df=pd.read_excel(ROOT/"data/SuperStore_Sales_Dataset.xlsx",sheet_name="Sheet1")
df["delivery_days"]=(df["Ship Date"]-df["Order Date"]).dt.days
assert df[["Sales","Profit","Order ID","Order Date","State"]].notna().all().all()
def report(keys, filename):
    g=df.groupby(keys).agg(sales=("Sales","sum"),profit=("Profit","sum"),
        distinct_orders=("Order ID","nunique"),quantity=("Quantity","sum"),
        line_count=("Sales","size"),avg_delivery_days=("delivery_days","mean")).reset_index()
    g["margin"]=g.profit/g.sales.where(g.sales!=0)
    g["status"]=g.profit.map(lambda x:"Review loss" if x<0 else "Monitor")
    assert abs(g.sales.sum()-df.Sales.sum())<.01 and abs(g.profit.sum()-df.Profit.sum())<.01
    g.sort_values("profit").to_csv(OUT/filename,index=False,float_format="%.8f")
    return g
state=report(["State"],"state_performance.csv")
report(["Region"],"region_performance.csv")
report(["State","Category","Sub-Category"],"state_product_detail.csv")
report(["Category"],"category_performance.csv")
monthly=df.assign(month=df["Order Date"].dt.to_period("M").astype(str)).groupby("month").agg(
    sales=("Sales","sum"),profit=("Profit","sum"),distinct_orders=("Order ID","nunique")).reset_index()
monthly["margin"]=monthly.profit/monthly.sales.where(monthly.sales!=0)
monthly.to_csv(OUT/"monthly_performance.csv",index=False,float_format="%.8f")
# Historical daily recorded sales. Dates without rows are treated as zero recorded sales.
daily=df.groupby(df["Order Date"].dt.normalize()).Sales.sum().sort_index()
observed_days=len(daily)
daily=daily.reindex(pd.date_range(daily.index.min(),daily.index.max()),fill_value=0)
holdout=daily.iloc[-15:]
train=daily.iloc[:-15]
baseline=float(train.iloc[-28:].mean())
test=pd.DataFrame({"date":holdout.index,"actual_sales":holdout.values,"baseline_forecast":baseline})
test["absolute_error"]=(test.actual_sales-test.baseline_forecast).abs()
test.to_csv(OUT/"forecast_holdout.csv",index=False,float_format="%.8f")
forecast_metrics={"training_end":str(train.index[-1].date()),"holdout_start":str(holdout.index[0].date()),
 "holdout_end":str(holdout.index[-1].date()),"training_window_days":28,"test_days":15,
 "observed_days":observed_days,"calendar_days":len(daily),"forecast_per_day":baseline,
 "actual_holdout_total":float(holdout.sum()),"forecast_holdout_total":baseline*15,
 "MAE":float(test.absolute_error.mean()),"WAPE":float(test.absolute_error.sum()/holdout.sum())}
future=pd.date_range(daily.index[-1]+pd.Timedelta(days=1),periods=15)
pd.DataFrame({"date":future,"baseline_forecast":float(daily.iloc[-28:].mean())}).to_csv(OUT/"historical_next_15_day_projection.csv",index=False,float_format="%.8f")
(OUT/"forecast_metrics.json").write_text(json.dumps(forecast_metrics,indent=2)+"\n")
checks={"rows":len(df),"distinct_orders":int(df["Order ID"].nunique()),"customers":int(df["Customer ID"].nunique()),
 "sales":float(df.Sales.sum()),"profit":float(df.Profit.sum()),"margin":float(df.Profit.sum()/df.Sales.sum()),
 "states_and_dc":len(state),"loss_locations":int((state.profit<0).sum()),"avg_line_delivery_days":float(df.delivery_days.mean()),
 "negative_delivery_days":int((df.delivery_days<0).sum()),"returns_flag_1_rows":int((df.Returns==1).sum()),
 "returns_missing_or_error_rows":int(df.Returns.isna().sum()),"order_ids_multiple_order_dates":int((df.groupby("Order ID")["Order Date"].nunique()>1).sum()),
 "start":str(df["Order Date"].min().date()),"end":str(df["Order Date"].max().date())}
(OUT/"source_checks.json").write_text(json.dumps(checks,indent=2)+"\n")
print(json.dumps(checks,indent=2))
print(json.dumps(forecast_metrics,indent=2))
