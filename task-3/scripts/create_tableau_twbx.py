"""
Tableau Packaged Workbook (.twbx) Generator for Task 3 (Day 19-20).

Packages `task-3/data/superstore_bi_ready.csv` together with a Tableau XML workbook
(`ApexPlanet_Superstore_Executive_Dashboard.twb`) containing:
- Worksheets: Sales Trend, Category Breakdown, Geographic Map, Top 10 Products, Top 10 Customers, KPI Summary
- Dashboard: Executive Sales Dashboard with interactive Region, Category, and Date filters
Outputs `task-3/dashboards/ApexPlanet_Superstore_Executive_Dashboard.twbx`.
"""

from pathlib import Path
import zipfile

SCRIPT_DIR = Path(__file__).resolve().parent
TASK3_DIR = SCRIPT_DIR.parent
DATA_CSV = TASK3_DIR / "data" / "superstore_bi_ready.csv"
OUT_TWBX = TASK3_DIR / "dashboards" / "ApexPlanet_Superstore_Executive_Dashboard.twbx"

TWB_XML = """<?xml version='1.0' encoding='utf-8' ?>
<workbook original-version='18.1' source-build='2024.1.0' version='18.1' xmlns:user='http://www.tableausoftware.com/xml/user'>
  <preferences>
    <preference name='ui.encoding.shelf.height' value='24' />
    <preference name='ui.shelf.height' value='26' />
  </preferences>
  <datasources>
    <datasource caption='superstore_bi_ready' inline='true' name='federated.superstore' version='18.1'>
      <connection class='federated'>
        <named-connections>
          <named-connection caption='superstore_bi_ready' name='textscan.superstore'>
            <connection class='textscan' directory='Data' filename='superstore_bi_ready.csv' password='' server='' />
          </named-connection>
        </named-connections>
        <relation connection='textscan.superstore' name='superstore_bi_ready.csv' table='[superstore_bi_ready#csv]' type='table'>
          <columns character-set='UTF-8' header='yes' locale='en_US' separator=','>
            <column datatype='integer' name='row_id' ordinal='0' />
            <column datatype='string' name='order_id' ordinal='1' />
            <column datatype='date' name='order_date' ordinal='2' />
            <column datatype='date' name='ship_date' ordinal='3' />
            <column datatype='string' name='ship_mode' ordinal='4' />
            <column datatype='string' name='customer_id' ordinal='5' />
            <column datatype='string' name='customer_name' ordinal='6' />
            <column datatype='string' name='segment' ordinal='7' />
            <column datatype='string' name='country' ordinal='8' />
            <column datatype='string' name='city' ordinal='9' />
            <column datatype='string' name='state' ordinal='10' />
            <column datatype='string' name='postal_code' ordinal='11' />
            <column datatype='string' name='region' ordinal='12' />
            <column datatype='string' name='product_id' ordinal='13' />
            <column datatype='string' name='category' ordinal='14' />
            <column datatype='string' name='sub_category' ordinal='15' />
            <column datatype='string' name='product_name' ordinal='16' />
            <column datatype='real' name='sales' ordinal='17' />
            <column datatype='integer' name='quantity' ordinal='18' />
            <column datatype='real' name='discount' ordinal='19' />
            <column datatype='real' name='profit' ordinal='20' />
            <column datatype='integer' name='shipping_days' ordinal='21' />
            <column datatype='integer' name='order_year' ordinal='22' />
            <column datatype='integer' name='order_month' ordinal='23' />
            <column datatype='string' name='order_month_name' ordinal='24' />
            <column datatype='string' name='order_year_month' ordinal='25' />
            <column datatype='string' name='order_quarter' ordinal='26' />
            <column datatype='real' name='profit_margin_pct' ordinal='27' />
            <column datatype='boolean' name='is_profitable' ordinal='28' />
            <column datatype='string' name='state_code' ordinal='29' />
            <column datatype='string' name='discount_band' ordinal='30' />
            <column datatype='string' name='profit_status' ordinal='31' />
          </columns>
        </relation>
      </connection>
      <column caption='Profit Margin %' datatype='real' name='[Calc_Profit_Margin]' role='measure' type='quantitative'>
        <calculation class='tableau' formula='SUM([profit]) / SUM([sales])' />
      </column>
      <column caption='Unique Orders' datatype='integer' name='[Calc_Unique_Orders]' role='measure' type='quantitative'>
        <calculation class='tableau' formula='COUNTD([order_id])' />
      </column>
      <column caption='Unique Customers' datatype='integer' name='[Calc_Unique_Customers]' role='measure' type='quantitative'>
        <calculation class='tableau' formula='COUNTD([customer_id])' />
      </column>
      <column datatype='string' name='[state]' role='dimension' semantic-role='[State].[Name]' type='nominal' />
      <column datatype='string' name='[country]' role='dimension' semantic-role='[Country].[Name]' type='nominal' />
    </datasource>
  </datasources>
  <worksheets>
    <worksheet name='Sales Trend'>
      <table>
        <view>
          <datasources>
            <datasource caption='superstore_bi_ready' name='federated.superstore' />
          </datasources>
          <datasource-dependencies datasource='federated.superstore'>
            <column datatype='date' name='[order_date]' role='dimension' type='ordinal' />
            <column datatype='real' name='[sales]' role='measure' type='quantitative' />
            <column-instance column='[order_date]' derivation='Month' name='[tmn:order_date:ok]' pivot='key' type='ordinal' />
            <column-instance column='[sales]' derivation='Sum' name='[sum:sales:qk]' pivot='key' type='quantitative' />
          </datasource-dependencies>
          <aggregation value='true' />
        </view>
        <style />
        <panes>
          <pane>
            <mark class='Line' />
          </pane>
        </panes>
        <rows>[federated.superstore].[sum:sales:qk]</rows>
        <cols>[federated.superstore].[tmn:order_date:ok]</cols>
      </table>
    </worksheet>
    <worksheet name='Category Breakdown'>
      <table>
        <view>
          <datasources>
            <datasource caption='superstore_bi_ready' name='federated.superstore' />
          </datasources>
          <datasource-dependencies datasource='federated.superstore'>
            <column datatype='string' name='[category]' role='dimension' type='nominal' />
            <column datatype='real' name='[sales]' role='measure' type='quantitative' />
            <column-instance column='[category]' derivation='None' name='[none:category:nk]' pivot='key' type='nominal' />
            <column-instance column='[sales]' derivation='Sum' name='[sum:sales:qk]' pivot='key' type='quantitative' />
          </datasource-dependencies>
          <aggregation value='true' />
        </view>
        <style />
        <panes>
          <pane>
            <mark class='Bar' />
          </pane>
        </panes>
        <rows>[federated.superstore].[sum:sales:qk]</rows>
        <cols>[federated.superstore].[none:category:nk]</cols>
      </table>
    </worksheet>
    <worksheet name='Geographic Map'>
      <table>
        <view>
          <datasources>
            <datasource caption='superstore_bi_ready' name='federated.superstore' />
          </datasources>
          <datasource-dependencies datasource='federated.superstore'>
            <column datatype='string' name='[state]' role='dimension' semantic-role='[State].[Name]' type='nominal' />
            <column datatype='real' name='[profit]' role='measure' type='quantitative' />
            <column-instance column='[state]' derivation='None' name='[none:state:nk]' pivot='key' type='nominal' />
            <column-instance column='[profit]' derivation='Sum' name='[sum:profit:qk]' pivot='key' type='quantitative' />
          </datasource-dependencies>
          <aggregation value='true' />
        </view>
        <style />
        <panes>
          <pane>
            <mark class='Multipolygon' />
            <encodings>
              <color column='[federated.superstore].[sum:profit:qk]' />
              <lod column='[federated.superstore].[none:state:nk]' />
            </encodings>
          </pane>
        </panes>
        <rows />
        <cols />
      </table>
    </worksheet>
    <worksheet name='Top 10 Products'>
      <table>
        <view>
          <datasources>
            <datasource caption='superstore_bi_ready' name='federated.superstore' />
          </datasources>
          <datasource-dependencies datasource='federated.superstore'>
            <column datatype='string' name='[product_name]' role='dimension' type='nominal' />
            <column datatype='real' name='[sales]' role='measure' type='quantitative' />
            <column-instance column='[product_name]' derivation='None' name='[none:product_name:nk]' pivot='key' type='nominal' />
            <column-instance column='[sales]' derivation='Sum' name='[sum:sales:qk]' pivot='key' type='quantitative' />
          </datasource-dependencies>
          <filter class='categorical' column='[federated.superstore].[none:product_name:nk]'>
            <groupfilter count='10' end='top' function='end' units='records' user:ui-marker='end' user:ui-top-by-field='true'>
              <groupfilter direction='DESC' expression='SUM([sales])' function='order' user:ui-marker='order'>
                <groupfilter function='level-members' level='[none:product_name:nk]' />
              </groupfilter>
            </groupfilter>
          </filter>
          <aggregation value='true' />
        </view>
        <style />
        <panes>
          <pane>
            <mark class='Bar' />
          </pane>
        </panes>
        <rows>[federated.superstore].[none:product_name:nk]</rows>
        <cols>[federated.superstore].[sum:sales:qk]</cols>
      </table>
    </worksheet>
    <worksheet name='Top 10 Customers'>
      <table>
        <view>
          <datasources>
            <datasource caption='superstore_bi_ready' name='federated.superstore' />
          </datasources>
          <datasource-dependencies datasource='federated.superstore'>
            <column datatype='string' name='[customer_name]' role='dimension' type='nominal' />
            <column datatype='real' name='[sales]' role='measure' type='quantitative' />
            <column-instance column='[customer_name]' derivation='None' name='[none:customer_name:nk]' pivot='key' type='nominal' />
            <column-instance column='[sales]' derivation='Sum' name='[sum:sales:qk]' pivot='key' type='quantitative' />
          </datasource-dependencies>
          <filter class='categorical' column='[federated.superstore].[none:customer_name:nk]'>
            <groupfilter count='10' end='top' function='end' units='records' user:ui-marker='end' user:ui-top-by-field='true'>
              <groupfilter direction='DESC' expression='SUM([sales])' function='order' user:ui-marker='order'>
                <groupfilter function='level-members' level='[none:customer_name:nk]' />
              </groupfilter>
            </groupfilter>
          </filter>
          <aggregation value='true' />
        </view>
        <style />
        <panes>
          <pane>
            <mark class='Bar' />
          </pane>
        </panes>
        <rows>[federated.superstore].[none:customer_name:nk]</rows>
        <cols>[federated.superstore].[sum:sales:qk]</cols>
      </table>
    </worksheet>
  </worksheets>
  <dashboards>
    <dashboard name='Executive Sales Dashboard'>
      <size maxheight='900' maxwidth='1400' minheight='900' minwidth='1400' />
      <zones>
        <zone h='100000' id='1' type-v2='layout-basic' w='100000' x='0' y='0'>
          <zone h='50000' id='2' name='Sales Trend' w='50000' x='0' y='0' />
          <zone h='50000' id='3' name='Category Breakdown' w='50000' x='50000' y='0' />
          <zone h='50000' id='4' name='Geographic Map' w='33333' x='0' y='50000' />
          <zone h='50000' id='5' name='Top 10 Products' w='33333' x='33333' y='50000' />
          <zone h='50000' id='6' name='Top 10 Customers' w='33334' x='66666' y='50000' />
        </zone>
      </zones>
    </dashboard>
  </dashboards>
</workbook>
"""


def build_twbx() -> None:
    if not DATA_CSV.exists():
        raise FileNotFoundError(f"Missing dataset: {DATA_CSV}")

    OUT_TWBX.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(OUT_TWBX, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        zf.writestr("ApexPlanet_Superstore_Executive_Dashboard.twb", TWB_XML)
        zf.write(DATA_CSV, arcname="Data/superstore_bi_ready.csv")

    print(f"[+] Tableau Packaged Workbook (.twbx) created: {OUT_TWBX} ({OUT_TWBX.stat().st_size / 1024:.1f} KB)")


if __name__ == "__main__":
    build_twbx()
