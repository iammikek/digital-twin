<!-- Source: PHP Documentation, php/doc-en, reference/trader/ini.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Runtime Configuration

| Name | Default | Changeable | Changelog |
|----|----|----|----|
| [trader.real_precision](#ini.trader.real-precision) | 3 | `INI_ALL` | Since trader 0.2.1 |
| [trader.real_round_mode](#ini.trader.real-round-mode) | HALF_DOWN | `INI_ALL` | Since trader 0.3.0 |

Trader Configure Options

`trader.real_precision` `int`  
All the values in the returned arrays will be rounded to this precision. However the calculations inside TA-Lib happen with unrounded values.

`trader.real_round_mode` `string`  
Controls the trader real rounding policy. Valid values are `HALF_UP`, `HALF_DOWN`, `HALF_EVEN` and `HALF_ODD`. The behaviour is identical to the [round()](#function.round) function used with the mode argument.
