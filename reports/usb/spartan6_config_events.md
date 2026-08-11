# Spartan-6 configuration event report

> **Safety:** Offline file analysis only. This report is not replay authorization.

## Source and method

Packet definitions are from [AMD/Xilinx UG380 v2.11](https://docs.amd.com/v/u/en-US/ug380) only: Tables 5-13,
5-23 through 5-30, 5-33, and 5-50. `AUTO_CRC` placement is marked
INFERRED because UG380 specifies the bitstream element and 32-bit CRC width,
while the repeated placement is established by this stream's packet alignment.

## Summary

- Normalized bytes: 463085
- Packet-parsed bytes including sync: 463068
- Non-packet bytes: 17 (16 pre-sync, 1 trailing)
- Unexplained bytes: 0
- Sync offset: 16
- Valid Type-1 / Type-2 packets: 437 / 72
- AUTO CRC values: 72
- Total FDRI words: 229938 (459876 bytes)
- IDCODE: `0x04002093`; XC6SLX16 masked match: True
- FLR: 1072
- Final DESYNC packet/data offsets: 463054 / 463056
- Structurally complete: True

## AD2 transport removal ledger

Every one of 288 removed bytes is covered by the JSON ledger.
The Markdown view groups contiguous command, length, and trailer fields.

| Transfer | Raw offset | Bytes | Hex | Class | Reason |
|---:|---:|---:|---|---|---|
| 1 | 0 | 1 | `19` | OBSERVED | constant 0x19 transfer prefix outside the declared clock-data extent |
| 1 | 1 | 2 | `ff1f` | OBSERVED | little-endian length-minus-one field; decoded value 8192 exactly bounds the retained bytes |
| 1 | 8195 | 2 | `8187` | INFERRED | transport trailer because it follows the validated declared clock-data extent |
| 2 | 8197 | 1 | `19` | OBSERVED | constant 0x19 transfer prefix outside the declared clock-data extent |
| 2 | 8198 | 2 | `ff1f` | OBSERVED | little-endian length-minus-one field; decoded value 8192 exactly bounds the retained bytes |
| 2 | 16392 | 2 | `8187` | INFERRED | transport trailer because it follows the validated declared clock-data extent |
| 3 | 16394 | 1 | `19` | OBSERVED | constant 0x19 transfer prefix outside the declared clock-data extent |
| 3 | 16395 | 2 | `ff1f` | OBSERVED | little-endian length-minus-one field; decoded value 8192 exactly bounds the retained bytes |
| 3 | 24589 | 2 | `8187` | INFERRED | transport trailer because it follows the validated declared clock-data extent |
| 4 | 24591 | 1 | `19` | OBSERVED | constant 0x19 transfer prefix outside the declared clock-data extent |
| 4 | 24592 | 2 | `ff1f` | OBSERVED | little-endian length-minus-one field; decoded value 8192 exactly bounds the retained bytes |
| 4 | 32786 | 2 | `8187` | INFERRED | transport trailer because it follows the validated declared clock-data extent |
| 5 | 32788 | 1 | `19` | OBSERVED | constant 0x19 transfer prefix outside the declared clock-data extent |
| 5 | 32789 | 2 | `ff1f` | OBSERVED | little-endian length-minus-one field; decoded value 8192 exactly bounds the retained bytes |
| 5 | 40983 | 2 | `8187` | INFERRED | transport trailer because it follows the validated declared clock-data extent |
| 6 | 40985 | 1 | `19` | OBSERVED | constant 0x19 transfer prefix outside the declared clock-data extent |
| 6 | 40986 | 2 | `ff1f` | OBSERVED | little-endian length-minus-one field; decoded value 8192 exactly bounds the retained bytes |
| 6 | 49180 | 2 | `8187` | INFERRED | transport trailer because it follows the validated declared clock-data extent |
| 7 | 49182 | 1 | `19` | OBSERVED | constant 0x19 transfer prefix outside the declared clock-data extent |
| 7 | 49183 | 2 | `ff1f` | OBSERVED | little-endian length-minus-one field; decoded value 8192 exactly bounds the retained bytes |
| 7 | 57377 | 2 | `8187` | INFERRED | transport trailer because it follows the validated declared clock-data extent |
| 8 | 57379 | 1 | `19` | OBSERVED | constant 0x19 transfer prefix outside the declared clock-data extent |
| 8 | 57380 | 2 | `ff1f` | OBSERVED | little-endian length-minus-one field; decoded value 8192 exactly bounds the retained bytes |
| 8 | 65574 | 2 | `8187` | INFERRED | transport trailer because it follows the validated declared clock-data extent |
| 9 | 65576 | 1 | `19` | OBSERVED | constant 0x19 transfer prefix outside the declared clock-data extent |
| 9 | 65577 | 2 | `ff1f` | OBSERVED | little-endian length-minus-one field; decoded value 8192 exactly bounds the retained bytes |
| 9 | 73771 | 2 | `8187` | INFERRED | transport trailer because it follows the validated declared clock-data extent |
| 10 | 73773 | 1 | `19` | OBSERVED | constant 0x19 transfer prefix outside the declared clock-data extent |
| 10 | 73774 | 2 | `ff1f` | OBSERVED | little-endian length-minus-one field; decoded value 8192 exactly bounds the retained bytes |
| 10 | 81968 | 2 | `8187` | INFERRED | transport trailer because it follows the validated declared clock-data extent |
| 11 | 81970 | 1 | `19` | OBSERVED | constant 0x19 transfer prefix outside the declared clock-data extent |
| 11 | 81971 | 2 | `ff1f` | OBSERVED | little-endian length-minus-one field; decoded value 8192 exactly bounds the retained bytes |
| 11 | 90165 | 2 | `8187` | INFERRED | transport trailer because it follows the validated declared clock-data extent |
| 12 | 90167 | 1 | `19` | OBSERVED | constant 0x19 transfer prefix outside the declared clock-data extent |
| 12 | 90168 | 2 | `ff1f` | OBSERVED | little-endian length-minus-one field; decoded value 8192 exactly bounds the retained bytes |
| 12 | 98362 | 2 | `8187` | INFERRED | transport trailer because it follows the validated declared clock-data extent |
| 13 | 98364 | 1 | `19` | OBSERVED | constant 0x19 transfer prefix outside the declared clock-data extent |
| 13 | 98365 | 2 | `ff1f` | OBSERVED | little-endian length-minus-one field; decoded value 8192 exactly bounds the retained bytes |
| 13 | 106559 | 2 | `8187` | INFERRED | transport trailer because it follows the validated declared clock-data extent |
| 14 | 106561 | 1 | `19` | OBSERVED | constant 0x19 transfer prefix outside the declared clock-data extent |
| 14 | 106562 | 2 | `ff1f` | OBSERVED | little-endian length-minus-one field; decoded value 8192 exactly bounds the retained bytes |
| 14 | 114756 | 2 | `8187` | INFERRED | transport trailer because it follows the validated declared clock-data extent |
| 15 | 114758 | 1 | `19` | OBSERVED | constant 0x19 transfer prefix outside the declared clock-data extent |
| 15 | 114759 | 2 | `ff1f` | OBSERVED | little-endian length-minus-one field; decoded value 8192 exactly bounds the retained bytes |
| 15 | 122953 | 2 | `8187` | INFERRED | transport trailer because it follows the validated declared clock-data extent |
| 16 | 122955 | 1 | `19` | OBSERVED | constant 0x19 transfer prefix outside the declared clock-data extent |
| 16 | 122956 | 2 | `ff1f` | OBSERVED | little-endian length-minus-one field; decoded value 8192 exactly bounds the retained bytes |
| 16 | 131150 | 2 | `8187` | INFERRED | transport trailer because it follows the validated declared clock-data extent |
| 17 | 131152 | 1 | `19` | OBSERVED | constant 0x19 transfer prefix outside the declared clock-data extent |
| 17 | 131153 | 2 | `ff1f` | OBSERVED | little-endian length-minus-one field; decoded value 8192 exactly bounds the retained bytes |
| 17 | 139347 | 2 | `8187` | INFERRED | transport trailer because it follows the validated declared clock-data extent |
| 18 | 139349 | 1 | `19` | OBSERVED | constant 0x19 transfer prefix outside the declared clock-data extent |
| 18 | 139350 | 2 | `ff1f` | OBSERVED | little-endian length-minus-one field; decoded value 8192 exactly bounds the retained bytes |
| 18 | 147544 | 2 | `8187` | INFERRED | transport trailer because it follows the validated declared clock-data extent |
| 19 | 147546 | 1 | `19` | OBSERVED | constant 0x19 transfer prefix outside the declared clock-data extent |
| 19 | 147547 | 2 | `ff1f` | OBSERVED | little-endian length-minus-one field; decoded value 8192 exactly bounds the retained bytes |
| 19 | 155741 | 2 | `8187` | INFERRED | transport trailer because it follows the validated declared clock-data extent |
| 20 | 155743 | 1 | `19` | OBSERVED | constant 0x19 transfer prefix outside the declared clock-data extent |
| 20 | 155744 | 2 | `ff1f` | OBSERVED | little-endian length-minus-one field; decoded value 8192 exactly bounds the retained bytes |
| 20 | 163938 | 2 | `8187` | INFERRED | transport trailer because it follows the validated declared clock-data extent |
| 21 | 163940 | 1 | `19` | OBSERVED | constant 0x19 transfer prefix outside the declared clock-data extent |
| 21 | 163941 | 2 | `ff1f` | OBSERVED | little-endian length-minus-one field; decoded value 8192 exactly bounds the retained bytes |
| 21 | 172135 | 2 | `8187` | INFERRED | transport trailer because it follows the validated declared clock-data extent |
| 22 | 172137 | 1 | `19` | OBSERVED | constant 0x19 transfer prefix outside the declared clock-data extent |
| 22 | 172138 | 2 | `ff1f` | OBSERVED | little-endian length-minus-one field; decoded value 8192 exactly bounds the retained bytes |
| 22 | 180332 | 2 | `8187` | INFERRED | transport trailer because it follows the validated declared clock-data extent |
| 23 | 180334 | 1 | `19` | OBSERVED | constant 0x19 transfer prefix outside the declared clock-data extent |
| 23 | 180335 | 2 | `ff1f` | OBSERVED | little-endian length-minus-one field; decoded value 8192 exactly bounds the retained bytes |
| 23 | 188529 | 2 | `8187` | INFERRED | transport trailer because it follows the validated declared clock-data extent |
| 24 | 188531 | 1 | `19` | OBSERVED | constant 0x19 transfer prefix outside the declared clock-data extent |
| 24 | 188532 | 2 | `ff1f` | OBSERVED | little-endian length-minus-one field; decoded value 8192 exactly bounds the retained bytes |
| 24 | 196726 | 2 | `8187` | INFERRED | transport trailer because it follows the validated declared clock-data extent |
| 25 | 196728 | 1 | `19` | OBSERVED | constant 0x19 transfer prefix outside the declared clock-data extent |
| 25 | 196729 | 2 | `ff1f` | OBSERVED | little-endian length-minus-one field; decoded value 8192 exactly bounds the retained bytes |
| 25 | 204923 | 2 | `8187` | INFERRED | transport trailer because it follows the validated declared clock-data extent |
| 26 | 204925 | 1 | `19` | OBSERVED | constant 0x19 transfer prefix outside the declared clock-data extent |
| 26 | 204926 | 2 | `ff1f` | OBSERVED | little-endian length-minus-one field; decoded value 8192 exactly bounds the retained bytes |
| 26 | 213120 | 2 | `8187` | INFERRED | transport trailer because it follows the validated declared clock-data extent |
| 27 | 213122 | 1 | `19` | OBSERVED | constant 0x19 transfer prefix outside the declared clock-data extent |
| 27 | 213123 | 2 | `ff1f` | OBSERVED | little-endian length-minus-one field; decoded value 8192 exactly bounds the retained bytes |
| 27 | 221317 | 2 | `8187` | INFERRED | transport trailer because it follows the validated declared clock-data extent |
| 28 | 221319 | 1 | `19` | OBSERVED | constant 0x19 transfer prefix outside the declared clock-data extent |
| 28 | 221320 | 2 | `ff1f` | OBSERVED | little-endian length-minus-one field; decoded value 8192 exactly bounds the retained bytes |
| 28 | 229514 | 2 | `8187` | INFERRED | transport trailer because it follows the validated declared clock-data extent |
| 29 | 229516 | 1 | `19` | OBSERVED | constant 0x19 transfer prefix outside the declared clock-data extent |
| 29 | 229517 | 2 | `ff1f` | OBSERVED | little-endian length-minus-one field; decoded value 8192 exactly bounds the retained bytes |
| 29 | 237711 | 2 | `8187` | INFERRED | transport trailer because it follows the validated declared clock-data extent |
| 30 | 237713 | 1 | `19` | OBSERVED | constant 0x19 transfer prefix outside the declared clock-data extent |
| 30 | 237714 | 2 | `ff1f` | OBSERVED | little-endian length-minus-one field; decoded value 8192 exactly bounds the retained bytes |
| 30 | 245908 | 2 | `8187` | INFERRED | transport trailer because it follows the validated declared clock-data extent |
| 31 | 245910 | 1 | `19` | OBSERVED | constant 0x19 transfer prefix outside the declared clock-data extent |
| 31 | 245911 | 2 | `ff1f` | OBSERVED | little-endian length-minus-one field; decoded value 8192 exactly bounds the retained bytes |
| 31 | 254105 | 2 | `8187` | INFERRED | transport trailer because it follows the validated declared clock-data extent |
| 32 | 254107 | 1 | `19` | OBSERVED | constant 0x19 transfer prefix outside the declared clock-data extent |
| 32 | 254108 | 2 | `ff1f` | OBSERVED | little-endian length-minus-one field; decoded value 8192 exactly bounds the retained bytes |
| 32 | 262302 | 2 | `8187` | INFERRED | transport trailer because it follows the validated declared clock-data extent |
| 33 | 262304 | 1 | `19` | OBSERVED | constant 0x19 transfer prefix outside the declared clock-data extent |
| 33 | 262305 | 2 | `ff1f` | OBSERVED | little-endian length-minus-one field; decoded value 8192 exactly bounds the retained bytes |
| 33 | 270499 | 2 | `8187` | INFERRED | transport trailer because it follows the validated declared clock-data extent |
| 34 | 270501 | 1 | `19` | OBSERVED | constant 0x19 transfer prefix outside the declared clock-data extent |
| 34 | 270502 | 2 | `ff1f` | OBSERVED | little-endian length-minus-one field; decoded value 8192 exactly bounds the retained bytes |
| 34 | 278696 | 2 | `8187` | INFERRED | transport trailer because it follows the validated declared clock-data extent |
| 35 | 278698 | 1 | `19` | OBSERVED | constant 0x19 transfer prefix outside the declared clock-data extent |
| 35 | 278699 | 2 | `ff1f` | OBSERVED | little-endian length-minus-one field; decoded value 8192 exactly bounds the retained bytes |
| 35 | 286893 | 2 | `8187` | INFERRED | transport trailer because it follows the validated declared clock-data extent |
| 36 | 286895 | 1 | `19` | OBSERVED | constant 0x19 transfer prefix outside the declared clock-data extent |
| 36 | 286896 | 2 | `ff1f` | OBSERVED | little-endian length-minus-one field; decoded value 8192 exactly bounds the retained bytes |
| 36 | 295090 | 2 | `8187` | INFERRED | transport trailer because it follows the validated declared clock-data extent |
| 37 | 295092 | 1 | `19` | OBSERVED | constant 0x19 transfer prefix outside the declared clock-data extent |
| 37 | 295093 | 2 | `ff1f` | OBSERVED | little-endian length-minus-one field; decoded value 8192 exactly bounds the retained bytes |
| 37 | 303287 | 2 | `8187` | INFERRED | transport trailer because it follows the validated declared clock-data extent |
| 38 | 303289 | 1 | `19` | OBSERVED | constant 0x19 transfer prefix outside the declared clock-data extent |
| 38 | 303290 | 2 | `ff1f` | OBSERVED | little-endian length-minus-one field; decoded value 8192 exactly bounds the retained bytes |
| 38 | 311484 | 2 | `8187` | INFERRED | transport trailer because it follows the validated declared clock-data extent |
| 39 | 311486 | 1 | `19` | OBSERVED | constant 0x19 transfer prefix outside the declared clock-data extent |
| 39 | 311487 | 2 | `ff1f` | OBSERVED | little-endian length-minus-one field; decoded value 8192 exactly bounds the retained bytes |
| 39 | 319681 | 2 | `8187` | INFERRED | transport trailer because it follows the validated declared clock-data extent |
| 40 | 319683 | 1 | `19` | OBSERVED | constant 0x19 transfer prefix outside the declared clock-data extent |
| 40 | 319684 | 2 | `ff1f` | OBSERVED | little-endian length-minus-one field; decoded value 8192 exactly bounds the retained bytes |
| 40 | 327878 | 2 | `8187` | INFERRED | transport trailer because it follows the validated declared clock-data extent |
| 41 | 327880 | 1 | `19` | OBSERVED | constant 0x19 transfer prefix outside the declared clock-data extent |
| 41 | 327881 | 2 | `ff1f` | OBSERVED | little-endian length-minus-one field; decoded value 8192 exactly bounds the retained bytes |
| 41 | 336075 | 2 | `8187` | INFERRED | transport trailer because it follows the validated declared clock-data extent |
| 42 | 336077 | 1 | `19` | OBSERVED | constant 0x19 transfer prefix outside the declared clock-data extent |
| 42 | 336078 | 2 | `ff1f` | OBSERVED | little-endian length-minus-one field; decoded value 8192 exactly bounds the retained bytes |
| 42 | 344272 | 2 | `8187` | INFERRED | transport trailer because it follows the validated declared clock-data extent |
| 43 | 344274 | 1 | `19` | OBSERVED | constant 0x19 transfer prefix outside the declared clock-data extent |
| 43 | 344275 | 2 | `ff1f` | OBSERVED | little-endian length-minus-one field; decoded value 8192 exactly bounds the retained bytes |
| 43 | 352469 | 2 | `8187` | INFERRED | transport trailer because it follows the validated declared clock-data extent |
| 44 | 352471 | 1 | `19` | OBSERVED | constant 0x19 transfer prefix outside the declared clock-data extent |
| 44 | 352472 | 2 | `ff1f` | OBSERVED | little-endian length-minus-one field; decoded value 8192 exactly bounds the retained bytes |
| 44 | 360666 | 2 | `8187` | INFERRED | transport trailer because it follows the validated declared clock-data extent |
| 45 | 360668 | 1 | `19` | OBSERVED | constant 0x19 transfer prefix outside the declared clock-data extent |
| 45 | 360669 | 2 | `ff1f` | OBSERVED | little-endian length-minus-one field; decoded value 8192 exactly bounds the retained bytes |
| 45 | 368863 | 2 | `8187` | INFERRED | transport trailer because it follows the validated declared clock-data extent |
| 46 | 368865 | 1 | `19` | OBSERVED | constant 0x19 transfer prefix outside the declared clock-data extent |
| 46 | 368866 | 2 | `ff1f` | OBSERVED | little-endian length-minus-one field; decoded value 8192 exactly bounds the retained bytes |
| 46 | 377060 | 2 | `8187` | INFERRED | transport trailer because it follows the validated declared clock-data extent |
| 47 | 377062 | 1 | `19` | OBSERVED | constant 0x19 transfer prefix outside the declared clock-data extent |
| 47 | 377063 | 2 | `ff1f` | OBSERVED | little-endian length-minus-one field; decoded value 8192 exactly bounds the retained bytes |
| 47 | 385257 | 2 | `8187` | INFERRED | transport trailer because it follows the validated declared clock-data extent |
| 48 | 385259 | 1 | `19` | OBSERVED | constant 0x19 transfer prefix outside the declared clock-data extent |
| 48 | 385260 | 2 | `ff1f` | OBSERVED | little-endian length-minus-one field; decoded value 8192 exactly bounds the retained bytes |
| 48 | 393454 | 2 | `8187` | INFERRED | transport trailer because it follows the validated declared clock-data extent |
| 49 | 393456 | 1 | `19` | OBSERVED | constant 0x19 transfer prefix outside the declared clock-data extent |
| 49 | 393457 | 2 | `ff1f` | OBSERVED | little-endian length-minus-one field; decoded value 8192 exactly bounds the retained bytes |
| 49 | 401651 | 2 | `8187` | INFERRED | transport trailer because it follows the validated declared clock-data extent |
| 50 | 401653 | 1 | `19` | OBSERVED | constant 0x19 transfer prefix outside the declared clock-data extent |
| 50 | 401654 | 2 | `ff1f` | OBSERVED | little-endian length-minus-one field; decoded value 8192 exactly bounds the retained bytes |
| 50 | 409848 | 2 | `8187` | INFERRED | transport trailer because it follows the validated declared clock-data extent |
| 51 | 409850 | 1 | `19` | OBSERVED | constant 0x19 transfer prefix outside the declared clock-data extent |
| 51 | 409851 | 2 | `ff1f` | OBSERVED | little-endian length-minus-one field; decoded value 8192 exactly bounds the retained bytes |
| 51 | 418045 | 2 | `8187` | INFERRED | transport trailer because it follows the validated declared clock-data extent |
| 52 | 418047 | 1 | `19` | OBSERVED | constant 0x19 transfer prefix outside the declared clock-data extent |
| 52 | 418048 | 2 | `ff1f` | OBSERVED | little-endian length-minus-one field; decoded value 8192 exactly bounds the retained bytes |
| 52 | 426242 | 2 | `8187` | INFERRED | transport trailer because it follows the validated declared clock-data extent |
| 53 | 426244 | 1 | `19` | OBSERVED | constant 0x19 transfer prefix outside the declared clock-data extent |
| 53 | 426245 | 2 | `ff1f` | OBSERVED | little-endian length-minus-one field; decoded value 8192 exactly bounds the retained bytes |
| 53 | 434439 | 2 | `8187` | INFERRED | transport trailer because it follows the validated declared clock-data extent |
| 54 | 434441 | 1 | `19` | OBSERVED | constant 0x19 transfer prefix outside the declared clock-data extent |
| 54 | 434442 | 2 | `ff1f` | OBSERVED | little-endian length-minus-one field; decoded value 8192 exactly bounds the retained bytes |
| 54 | 442636 | 2 | `8187` | INFERRED | transport trailer because it follows the validated declared clock-data extent |
| 55 | 442638 | 1 | `19` | OBSERVED | constant 0x19 transfer prefix outside the declared clock-data extent |
| 55 | 442639 | 2 | `ff1f` | OBSERVED | little-endian length-minus-one field; decoded value 8192 exactly bounds the retained bytes |
| 55 | 450833 | 2 | `8187` | INFERRED | transport trailer because it follows the validated declared clock-data extent |
| 56 | 450835 | 1 | `19` | OBSERVED | constant 0x19 transfer prefix outside the declared clock-data extent |
| 56 | 450836 | 2 | `ff1f` | OBSERVED | little-endian length-minus-one field; decoded value 8192 exactly bounds the retained bytes |
| 56 | 459030 | 2 | `8187` | INFERRED | transport trailer because it follows the validated declared clock-data extent |
| 57 | 459032 | 1 | `19` | OBSERVED | constant 0x19 transfer prefix outside the declared clock-data extent |
| 57 | 459033 | 2 | `ec10` | OBSERVED | little-endian length-minus-one field; decoded value 4333 exactly bounds the retained bytes |
| 57 | 463368 | 5 | `1b06008187` | INFERRED | transport trailer because it follows the validated declared clock-data extent |

## Ordered events

Type-2 payloads are represented completely by offset, word count, SHA-256,
and first/last words; the large payload is not duplicated in this report.

| Seq | Offset | Raw header/count words | Type | Op | Register | Words | Data | Meaning |
|---:|---:|---|---|---|---|---:|---|---|
| 0 | 0 | `ffffffffffffffffffffffffffffffff` | PRE_SYNC |  |  |  | `{"bytes": 16}` | bytes before synchronization; all 0xff |
| 1 | 16 | `0xaa99 0x5566` | SYNC |  |  |  | `{}` | Spartan-6 synchronization words (UG380 Table 5-50) |
| 2 | 20 | `0x30a1` | TYPE1 | WRITE | CMD | 1 | `0x0007` | CMD RCRC |
| 3 | 24 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 4 | 26 | `0x31a1` | TYPE1 | WRITE | FLR | 1 | `0x0430` | FLR frame length 1072 16-bit words |
| 5 | 30 | `0x3141` | TYPE1 | WRITE | COR1 | 1 | `0x3d06` | WRITE 1 word(s) to COR1 |
| 6 | 34 | `0x3161` | TYPE1 | WRITE | COR2 | 1 | `0x09ee` | WRITE 1 word(s) to COR2 |
| 7 | 38 | `0x31c2` | TYPE1 | WRITE | IDCODE | 2 | `0x0400 0x2093` | IDCODE 0x04002093; XC6SLX16 masked match=true |
| 8 | 44 | `0x30e1` | TYPE1 | WRITE | MASK | 1 | `0x00cf` | WRITE 1 word(s) to MASK |
| 9 | 48 | `0x30c1` | TYPE1 | WRITE | CTL | 1 | `0x0091` | WRITE 1 word(s) to CTL |
| 10 | 52 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 11 | 54 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 12 | 56 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 13 | 58 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 14 | 60 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 15 | 62 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 16 | 64 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 17 | 66 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 18 | 68 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 19 | 70 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 20 | 72 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 21 | 74 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 22 | 76 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 23 | 78 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 24 | 80 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 25 | 82 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 26 | 84 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 27 | 86 | `0x3381` | TYPE1 | WRITE | CCLK_FREQ | 1 | `0x3cc8` | WRITE 1 word(s) to CCLK_FREQ |
| 28 | 90 | `0x3181` | TYPE1 | WRITE | PWRDN_REG | 1 | `0x0881` | WRITE 1 word(s) to PWRDN_REG |
| 29 | 94 | `0x3421` | TYPE1 | WRITE | EYE_MASK | 1 | `0x0000` | WRITE 1 word(s) to EYE_MASK |
| 30 | 98 | `0x3201` | TYPE1 | WRITE | HC_OPT_REG | 1 | `0x001f` | WRITE 1 word(s) to HC_OPT_REG |
| 31 | 102 | `0x31e1` | TYPE1 | WRITE | CWDT | 1 | `0xffff` | WRITE 1 word(s) to CWDT |
| 32 | 106 | `0x3321` | TYPE1 | WRITE | PU_GWE | 1 | `0x0005` | WRITE 1 word(s) to PU_GWE |
| 33 | 110 | `0x3341` | TYPE1 | WRITE | PU_GTS | 1 | `0x0004` | WRITE 1 word(s) to PU_GTS |
| 34 | 114 | `0x3301` | TYPE1 | WRITE | MODE_REG | 1 | `0x0100` | WRITE 1 word(s) to MODE_REG |
| 35 | 118 | `0x3261` | TYPE1 | WRITE | GENERAL1 | 1 | `0x0000` | WRITE 1 word(s) to GENERAL1 |
| 36 | 122 | `0x3281` | TYPE1 | WRITE | GENERAL2 | 1 | `0x0000` | WRITE 1 word(s) to GENERAL2 |
| 37 | 126 | `0x32a1` | TYPE1 | WRITE | GENERAL3 | 1 | `0x0000` | WRITE 1 word(s) to GENERAL3 |
| 38 | 130 | `0x32c1` | TYPE1 | WRITE | GENERAL4 | 1 | `0x0000` | WRITE 1 word(s) to GENERAL4 |
| 39 | 134 | `0x32e1` | TYPE1 | WRITE | GENERAL5 | 1 | `0x0000` | WRITE 1 word(s) to GENERAL5 |
| 40 | 138 | `0x33a1` | TYPE1 | WRITE | SEU_OPT | 1 | `0x1be2` | WRITE 1 word(s) to SEU_OPT |
| 41 | 142 | `0x33c2` | TYPE1 | WRITE | EXP_SIGN | 2 | `0x0000 0x0000` | WRITE 2 word(s) to EXP_SIGN |
| 42 | 148 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 43 | 150 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 44 | 152 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0000 0x0000` | FAR_MAJ=0x0000, FAR_MIN=0x0000 |
| 45 | 158 | `0x30a1` | TYPE1 | WRITE | CMD | 1 | `0x0001` | CMD WCFG |
| 46 | 162 | `0x5060 0x0000 0x0041` | TYPE2 | WRITE | FDRI | 65 | `sha256=e55a5c27736a8761c8e96acec072102325e08cb2d0dbb4d4702cfe38f8ab0709; first=0x0000 0x0000 0x0000 0x0000 0x0000 0x0000 0x0000 0x0000; last=0x0000 0x0000 0x0000 0x0000 0x0000 0x0000 0x0000 0x0000` | FDRI configuration-data write, 65 16-bit words |
| 47 | 298 | `0x0009 0x5d21` | AUTO_CRC | CHECK | CRC | 2 | `0x00095d21` | 32-bit automatic CRC value following FDRI data |
| 48 | 302 | `0x30a1` | TYPE1 | WRITE | CMD | 1 | `0x0002` | CMD MFW |
| 49 | 306 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 50 | 308 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 51 | 310 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 52 | 312 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 53 | 314 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 54 | 316 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 55 | 318 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 56 | 320 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 57 | 322 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 58 | 332 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0001 0x0001` | FAR_MAJ=0x0001, FAR_MIN=0x0001 |
| 59 | 338 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 60 | 348 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0001 0x000c` | FAR_MAJ=0x0001, FAR_MIN=0x000c |
| 61 | 354 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 62 | 364 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0001 0x0013` | FAR_MAJ=0x0001, FAR_MIN=0x0013 |
| 63 | 370 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 64 | 380 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0001 0x0015` | FAR_MAJ=0x0001, FAR_MIN=0x0015 |
| 65 | 386 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 66 | 396 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0001 0x0019` | FAR_MAJ=0x0001, FAR_MIN=0x0019 |
| 67 | 402 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 68 | 412 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0001 0x001a` | FAR_MAJ=0x0001, FAR_MIN=0x001a |
| 69 | 418 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 70 | 428 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0004 0x0015` | FAR_MAJ=0x0004, FAR_MIN=0x0015 |
| 71 | 434 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 72 | 444 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0004 0x0016` | FAR_MAJ=0x0004, FAR_MIN=0x0016 |
| 73 | 450 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 74 | 460 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0007 0x0015` | FAR_MAJ=0x0007, FAR_MIN=0x0015 |
| 75 | 466 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 76 | 476 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x000c 0x001e` | FAR_MAJ=0x000c, FAR_MIN=0x001e |
| 77 | 482 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 78 | 492 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0013 0x0015` | FAR_MAJ=0x0013, FAR_MIN=0x0015 |
| 79 | 498 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 80 | 508 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0013 0x0017` | FAR_MAJ=0x0013, FAR_MIN=0x0017 |
| 81 | 514 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 82 | 524 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0016 0x0015` | FAR_MAJ=0x0016, FAR_MIN=0x0015 |
| 83 | 530 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 84 | 540 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0016 0x0016` | FAR_MAJ=0x0016, FAR_MIN=0x0016 |
| 85 | 546 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 86 | 556 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0019 0x0002` | FAR_MAJ=0x0019, FAR_MIN=0x0002 |
| 87 | 562 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 88 | 572 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0019 0x0007` | FAR_MAJ=0x0019, FAR_MIN=0x0007 |
| 89 | 578 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 90 | 588 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0019 0x000c` | FAR_MAJ=0x0019, FAR_MIN=0x000c |
| 91 | 594 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 92 | 604 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0019 0x0010` | FAR_MAJ=0x0019, FAR_MIN=0x0010 |
| 93 | 610 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 94 | 620 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0019 0x0011` | FAR_MAJ=0x0019, FAR_MIN=0x0011 |
| 95 | 626 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 96 | 636 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0019 0x0012` | FAR_MAJ=0x0019, FAR_MIN=0x0012 |
| 97 | 642 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 98 | 652 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0019 0x0013` | FAR_MAJ=0x0019, FAR_MIN=0x0013 |
| 99 | 658 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 100 | 668 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0019 0x0014` | FAR_MAJ=0x0019, FAR_MIN=0x0014 |
| 101 | 674 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 102 | 684 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0019 0x0015` | FAR_MAJ=0x0019, FAR_MIN=0x0015 |
| 103 | 690 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 104 | 700 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0019 0x0018` | FAR_MAJ=0x0019, FAR_MIN=0x0018 |
| 105 | 706 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 106 | 716 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0019 0x0019` | FAR_MAJ=0x0019, FAR_MIN=0x0019 |
| 107 | 722 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 108 | 732 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0019 0x001a` | FAR_MAJ=0x0019, FAR_MIN=0x001a |
| 109 | 738 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 110 | 748 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0000 0x0001` | FAR_MAJ=0x0000, FAR_MIN=0x0001 |
| 111 | 754 | `0x30a1` | TYPE1 | WRITE | CMD | 1 | `0x0001` | CMD WCFG |
| 112 | 758 | `0x5060 0x0000 0x0145` | TYPE2 | WRITE | FDRI | 325 | `sha256=136b3ff2e4db10d9cc4222de3b7e818c717fcf0599bde938f03549f021f1d2a8; first=0x0000 0x0000 0x0000 0x0000 0x0000 0x0000 0x0000 0x0000; last=0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff` | FDRI configuration-data write, 325 16-bit words |
| 113 | 1414 | `0x002c 0xeec7` | AUTO_CRC | CHECK | CRC | 2 | `0x002ceec7` | 32-bit automatic CRC value following FDRI data |
| 114 | 1418 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0001 0x0002` | FAR_MAJ=0x0001, FAR_MIN=0x0002 |
| 115 | 1424 | `0x5060 0x0000 0x02cb` | TYPE2 | WRITE | FDRI | 715 | `sha256=b41401277c6530c62e73a9ed8d726062a4afd0ddd1f0bd7b1adfb377d8d1c0e9; first=0x1000 0x0000 0x0000 0x0000 0x0000 0x0000 0x0000 0x0000; last=0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff` | FDRI configuration-data write, 715 16-bit words |
| 116 | 2860 | `0x0014 0x65a5` | AUTO_CRC | CHECK | CRC | 2 | `0x001465a5` | 32-bit automatic CRC value following FDRI data |
| 117 | 2864 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0001 0x000d` | FAR_MAJ=0x0001, FAR_MIN=0x000d |
| 118 | 2870 | `0x5060 0x0000 0x01c7` | TYPE2 | WRITE | FDRI | 455 | `sha256=c0bea3743820e954dcc1d6c46cae70216e11fac21be135ef375342e44de1930a; first=0x0000 0x0000 0x0000 0x0000 0x0000 0x0000 0x0000 0x0000; last=0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff` | FDRI configuration-data write, 455 16-bit words |
| 119 | 3786 | `0x0009 0x54a0` | AUTO_CRC | CHECK | CRC | 2 | `0x000954a0` | 32-bit automatic CRC value following FDRI data |
| 120 | 3790 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0001 0x0014` | FAR_MAJ=0x0001, FAR_MIN=0x0014 |
| 121 | 3796 | `0x5060 0x0000 0x0082` | TYPE2 | WRITE | FDRI | 130 | `sha256=5dcea09eae59a7bed6eba91746792010dcc1ece8e7598badfdd16ed1d8981b68; first=0x0000 0x0000 0x0000 0x0000 0x0000 0x0000 0x0000 0x0000; last=0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff` | FDRI configuration-data write, 130 16-bit words |
| 122 | 4062 | `0x0027 0x524a` | AUTO_CRC | CHECK | CRC | 2 | `0x0027524a` | 32-bit automatic CRC value following FDRI data |
| 123 | 4066 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0001 0x0016` | FAR_MAJ=0x0001, FAR_MIN=0x0016 |
| 124 | 4072 | `0x5060 0x0000 0x0104` | TYPE2 | WRITE | FDRI | 260 | `sha256=72ef7cda855792aeccbb31e3b13c4d80bfe9892c3cd3fdf8d8a9ab27b02e4a0a; first=0x0000 0x0000 0x0000 0x0000 0x0000 0x0000 0x0000 0x0000; last=0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff` | FDRI configuration-data write, 260 16-bit words |
| 125 | 4598 | `0x002a 0xcf55` | AUTO_CRC | CHECK | CRC | 2 | `0x002acf55` | 32-bit automatic CRC value following FDRI data |
| 126 | 4602 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0001 0x001b` | FAR_MAJ=0x0001, FAR_MIN=0x001b |
| 127 | 4608 | `0x5060 0x0000 0x15d6` | TYPE2 | WRITE | FDRI | 5590 | `sha256=a89c59dfadf6f4fe5c39cd89e14666a736b159da562da84d9afff62d25eff0ae; first=0x0000 0x0000 0x0000 0x0000 0x0000 0x0000 0x0000 0x0000; last=0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff` | FDRI configuration-data write, 5590 16-bit words |
| 128 | 15794 | `0x0021 0x4295` | AUTO_CRC | CHECK | CRC | 2 | `0x00214295` | 32-bit automatic CRC value following FDRI data |
| 129 | 15798 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0004 0x0017` | FAR_MAJ=0x0004, FAR_MIN=0x0017 |
| 130 | 15804 | `0x5060 0x0000 0x0041` | TYPE2 | WRITE | FDRI | 65 | `sha256=9aec8873bee66a459e8944fb89ceba0677f83fa6ef0f88c7e718a496af684d0e; first=0x757b 0x0000 0x0000 0x0000 0x0000 0x0000 0x0000 0x0000; last=0x0000 0x0000 0x0000 0x0000 0x0000 0x0000 0x0000 0xdeae` | FDRI configuration-data write, 65 16-bit words |
| 131 | 15940 | `0x0030 0xc9b5` | AUTO_CRC | CHECK | CRC | 2 | `0x0030c9b5` | 32-bit automatic CRC value following FDRI data |
| 132 | 15944 | `0x30a1` | TYPE1 | WRITE | CMD | 1 | `0x0002` | CMD MFW |
| 133 | 15948 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 134 | 15950 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 135 | 15952 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 136 | 15954 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 137 | 15956 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 138 | 15958 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 139 | 15960 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 140 | 15962 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 141 | 15964 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 142 | 15974 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0016 0x0017` | FAR_MAJ=0x0016, FAR_MIN=0x0017 |
| 143 | 15980 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 144 | 15990 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0004 0x0018` | FAR_MAJ=0x0004, FAR_MIN=0x0018 |
| 145 | 15996 | `0x30a1` | TYPE1 | WRITE | CMD | 1 | `0x0001` | CMD WCFG |
| 146 | 16000 | `0x5060 0x0000 0x0041` | TYPE2 | WRITE | FDRI | 65 | `sha256=2213dcf36bfff29f85fa45df436d858ff88b9fd72dbbadf343b470a248a8f0b6; first=0x60c6 0x03c0 0x0000 0x0000 0x0000 0x02b1 0xe000 0x0000; last=0x0000 0x0000 0x0d40 0x0000 0x0000 0x0000 0x03c0 0x6306` | FDRI configuration-data write, 65 16-bit words |
| 147 | 16136 | `0x0035 0x39fd` | AUTO_CRC | CHECK | CRC | 2 | `0x003539fd` | 32-bit automatic CRC value following FDRI data |
| 148 | 16140 | `0x30a1` | TYPE1 | WRITE | CMD | 1 | `0x0002` | CMD MFW |
| 149 | 16144 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 150 | 16146 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 151 | 16148 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 152 | 16150 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 153 | 16152 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 154 | 16154 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 155 | 16156 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 156 | 16158 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 157 | 16160 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 158 | 16170 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0016 0x0018` | FAR_MAJ=0x0016, FAR_MIN=0x0018 |
| 159 | 16176 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 160 | 16186 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0005 0x0000` | FAR_MAJ=0x0005, FAR_MIN=0x0000 |
| 161 | 16192 | `0x30a1` | TYPE1 | WRITE | CMD | 1 | `0x0001` | CMD WCFG |
| 162 | 16196 | `0x5060 0x0000 0x1513` | TYPE2 | WRITE | FDRI | 5395 | `sha256=02785a60c2fbc998ea656191c73d2b8991a142a385a7ffdea2f12f1ba4c2e751; first=0x0084 0x0000 0x0004 0x0004 0x1103 0x8200 0x1000 0x0002; last=0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff` | FDRI configuration-data write, 5395 16-bit words |
| 163 | 26992 | `0x0005 0x09d9` | AUTO_CRC | CHECK | CRC | 2 | `0x000509d9` | 32-bit automatic CRC value following FDRI data |
| 164 | 26996 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0007 0x0016` | FAR_MAJ=0x0007, FAR_MIN=0x0016 |
| 165 | 27002 | `0x5060 0x0000 0x275b` | TYPE2 | WRITE | FDRI | 10075 | `sha256=a0556b6247588b0d9aecee3b9f121834ae9f0acb5a0d22c5e84b7b80f62afec9; first=0x0000 0x0000 0x0000 0x0010 0x0000 0x0000 0x0000 0x0000; last=0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff` | FDRI configuration-data write, 10075 16-bit words |
| 166 | 47158 | `0x0015 0xb756` | AUTO_CRC | CHECK | CRC | 2 | `0x0015b756` | 32-bit automatic CRC value following FDRI data |
| 167 | 47162 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x000d 0x0000` | FAR_MAJ=0x000d, FAR_MIN=0x0000 |
| 168 | 47168 | `0x5060 0x0000 0x340d` | TYPE2 | WRITE | FDRI | 13325 | `sha256=3a3974027795e65f259465aeaeae12ab3bbe33295d8c6fb8f9d50498a7a673e0; first=0x0020 0x04a0 0x0520 0x2080 0x8480 0x2080 0x2080 0x2180; last=0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff` | FDRI configuration-data write, 13325 16-bit words |
| 169 | 73824 | `0x0001 0x0394` | AUTO_CRC | CHECK | CRC | 2 | `0x00010394` | 32-bit automatic CRC value following FDRI data |
| 170 | 73828 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0013 0x0016` | FAR_MAJ=0x0013, FAR_MIN=0x0016 |
| 171 | 73834 | `0x5060 0x0000 0x0082` | TYPE2 | WRITE | FDRI | 130 | `sha256=53128e50f92161e329aa38390162d9e2571d8bb16afa53f9826fb2a70efdf80f; first=0x0000 0x0000 0x0000 0x1010 0x4000 0x0000 0x0000 0x0000; last=0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff` | FDRI configuration-data write, 130 16-bit words |
| 172 | 74100 | `0x002d 0xc6b3` | AUTO_CRC | CHECK | CRC | 2 | `0x002dc6b3` | 32-bit automatic CRC value following FDRI data |
| 173 | 74104 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0014 0x0000` | FAR_MAJ=0x0014, FAR_MIN=0x0000 |
| 174 | 74110 | `0x5060 0x0000 0x1513` | TYPE2 | WRITE | FDRI | 5395 | `sha256=fd9c782366457e455b374f2a451451d208f5b91ab7557e354c864a36c9866487; first=0x0000 0x2080 0x4000 0x0010 0x0002 0x2000 0x0800 0x0290; last=0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff` | FDRI configuration-data write, 5395 16-bit words |
| 175 | 84906 | `0x0038 0x7efc` | AUTO_CRC | CHECK | CRC | 2 | `0x00387efc` | 32-bit automatic CRC value following FDRI data |
| 176 | 84910 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0017 0x0000` | FAR_MAJ=0x0017, FAR_MIN=0x0000 |
| 177 | 84916 | `0x5060 0x0000 0x1040` | TYPE2 | WRITE | FDRI | 4160 | `sha256=546ebba6bd3dbc5522f9800f722f6e42eb136e5acd0cf24df1d53541849b84ed; first=0x8405 0x0010 0x2010 0x2010 0x2000 0x2040 0x0010 0x0000; last=0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff` | FDRI configuration-data write, 4160 16-bit words |
| 178 | 93242 | `0x0024 0xca40` | AUTO_CRC | CHECK | CRC | 2 | `0x0024ca40` | 32-bit automatic CRC value following FDRI data |
| 179 | 93246 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0019 0x0003` | FAR_MAJ=0x0019, FAR_MIN=0x0003 |
| 180 | 93252 | `0x5060 0x0000 0x0145` | TYPE2 | WRITE | FDRI | 325 | `sha256=cb63c2f850afc7e1c43764d8585b8e9250cf144976446e42419f4a6c4ec9136f; first=0x0000 0x0000 0x0000 0x0000 0x0000 0x0000 0x0000 0x0000; last=0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff` | FDRI configuration-data write, 325 16-bit words |
| 181 | 93908 | `0x003f 0xccb2` | AUTO_CRC | CHECK | CRC | 2 | `0x003fccb2` | 32-bit automatic CRC value following FDRI data |
| 182 | 93912 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0019 0x0008` | FAR_MAJ=0x0019, FAR_MIN=0x0008 |
| 183 | 93918 | `0x5060 0x0000 0x0145` | TYPE2 | WRITE | FDRI | 325 | `sha256=646f95bc7f2345861aa5c0c28f4278bad6234d9612e8348bac6fe065a95edb1c; first=0x0000 0x0000 0x0000 0x0000 0x0000 0x0000 0x0000 0x0000; last=0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff` | FDRI configuration-data write, 325 16-bit words |
| 184 | 94574 | `0x0027 0x120e` | AUTO_CRC | CHECK | CRC | 2 | `0x0027120e` | 32-bit automatic CRC value following FDRI data |
| 185 | 94578 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0019 0x000d` | FAR_MAJ=0x0019, FAR_MIN=0x000d |
| 186 | 94584 | `0x5060 0x0000 0x0104` | TYPE2 | WRITE | FDRI | 260 | `sha256=ad5ee27e4d6fa7bdb72c8057d8114a2e72d50710a73e98aeb91388bdc85a4e7b; first=0x0000 0x0000 0x0000 0x0000 0x0000 0x0000 0x0000 0x0000; last=0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff` | FDRI configuration-data write, 260 16-bit words |
| 187 | 95110 | `0x0013 0xaaa8` | AUTO_CRC | CHECK | CRC | 2 | `0x0013aaa8` | 32-bit automatic CRC value following FDRI data |
| 188 | 95114 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0019 0x0016` | FAR_MAJ=0x0019, FAR_MIN=0x0016 |
| 189 | 95120 | `0x5060 0x0000 0x00c3` | TYPE2 | WRITE | FDRI | 195 | `sha256=99685a7707c9e98f952d70d61cad016ca02f1343f4a16f2c21a83120da72d182; first=0x0000 0x0000 0x0000 0x0000 0x0000 0x0000 0x0000 0x0000; last=0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff` | FDRI configuration-data write, 195 16-bit words |
| 190 | 95516 | `0x000a 0xbe53` | AUTO_CRC | CHECK | CRC | 2 | `0x000abe53` | 32-bit automatic CRC value following FDRI data |
| 191 | 95520 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0019 0x001b` | FAR_MAJ=0x0019, FAR_MIN=0x001b |
| 192 | 95526 | `0x5060 0x0000 0x02cb` | TYPE2 | WRITE | FDRI | 715 | `sha256=b22db403255e212dfb0de84f536a4f11c4b12405e4eb8ecdbbca8f532c14a05d; first=0x0000 0x0000 0x0000 0x0000 0x0000 0x0000 0x0000 0x0000; last=0x0000 0x0000 0x0000 0x0000 0x0000 0x0000 0x0000 0x0000` | FDRI configuration-data write, 715 16-bit words |
| 193 | 96962 | `0x0009 0x3735` | AUTO_CRC | CHECK | CRC | 2 | `0x00093735` | 32-bit automatic CRC value following FDRI data |
| 194 | 96966 | `0x30a1` | TYPE1 | WRITE | CMD | 1 | `0x0002` | CMD MFW |
| 195 | 96970 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 196 | 96972 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 197 | 96974 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 198 | 96976 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 199 | 96978 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 200 | 96980 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 201 | 96982 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 202 | 96984 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 203 | 96986 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 204 | 96996 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0101 0x0005` | FAR_MAJ=0x0101, FAR_MIN=0x0005 |
| 205 | 97002 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 206 | 97012 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0101 0x0015` | FAR_MAJ=0x0101, FAR_MIN=0x0015 |
| 207 | 97018 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 208 | 97028 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0101 0x0017` | FAR_MAJ=0x0101, FAR_MIN=0x0017 |
| 209 | 97034 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 210 | 97044 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0101 0x0019` | FAR_MAJ=0x0101, FAR_MIN=0x0019 |
| 211 | 97050 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 212 | 97060 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0101 0x001a` | FAR_MAJ=0x0101, FAR_MIN=0x001a |
| 213 | 97066 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 214 | 97076 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0104 0x0015` | FAR_MAJ=0x0104, FAR_MIN=0x0015 |
| 215 | 97082 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 216 | 97092 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0104 0x0016` | FAR_MAJ=0x0104, FAR_MIN=0x0016 |
| 217 | 97098 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 218 | 97108 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0107 0x0015` | FAR_MAJ=0x0107, FAR_MIN=0x0015 |
| 219 | 97114 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 220 | 97124 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0113 0x0015` | FAR_MAJ=0x0113, FAR_MIN=0x0015 |
| 221 | 97130 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 222 | 97140 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0116 0x0015` | FAR_MAJ=0x0116, FAR_MIN=0x0015 |
| 223 | 97146 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 224 | 97156 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0116 0x0016` | FAR_MAJ=0x0116, FAR_MIN=0x0016 |
| 225 | 97162 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 226 | 97172 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0119 0x0007` | FAR_MAJ=0x0119, FAR_MIN=0x0007 |
| 227 | 97178 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 228 | 97188 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0119 0x0010` | FAR_MAJ=0x0119, FAR_MIN=0x0010 |
| 229 | 97194 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 230 | 97204 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0119 0x0011` | FAR_MAJ=0x0119, FAR_MIN=0x0011 |
| 231 | 97210 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 232 | 97220 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0119 0x0015` | FAR_MAJ=0x0119, FAR_MIN=0x0015 |
| 233 | 97226 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 234 | 97236 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0119 0x0019` | FAR_MAJ=0x0119, FAR_MIN=0x0019 |
| 235 | 97242 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 236 | 97252 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0119 0x001a` | FAR_MAJ=0x0119, FAR_MIN=0x001a |
| 237 | 97258 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 238 | 97268 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0101 0x0002` | FAR_MAJ=0x0101, FAR_MIN=0x0002 |
| 239 | 97274 | `0x30a1` | TYPE1 | WRITE | CMD | 1 | `0x0001` | CMD WCFG |
| 240 | 97278 | `0x5060 0x0000 0x0104` | TYPE2 | WRITE | FDRI | 260 | `sha256=85f61779916639be4eb1b9cbc7371c3b0bb1d7b5bfd42820751c39abfc0e350f; first=0x2080 0x0000 0x0000 0x0000 0x1100 0x0000 0x0000 0x0000; last=0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff` | FDRI configuration-data write, 260 16-bit words |
| 241 | 97804 | `0x0031 0x2e65` | AUTO_CRC | CHECK | CRC | 2 | `0x00312e65` | 32-bit automatic CRC value following FDRI data |
| 242 | 97808 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0101 0x0006` | FAR_MAJ=0x0101, FAR_MIN=0x0006 |
| 243 | 97814 | `0x5060 0x0000 0x0410` | TYPE2 | WRITE | FDRI | 1040 | `sha256=52d47bdab669a408af40b1ded29ea3409d61043e749e7abaa6dcfd8deae7f9c7; first=0x0100 0x0000 0x0000 0x0000 0xc000 0x0000 0x0000 0x0000; last=0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff` | FDRI configuration-data write, 1040 16-bit words |
| 244 | 99900 | `0x0011 0x600b` | AUTO_CRC | CHECK | CRC | 2 | `0x0011600b` | 32-bit automatic CRC value following FDRI data |
| 245 | 99904 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0101 0x0016` | FAR_MAJ=0x0101, FAR_MIN=0x0016 |
| 246 | 99910 | `0x5060 0x0000 0x0082` | TYPE2 | WRITE | FDRI | 130 | `sha256=fc7766c9932d18a728428db86c3b7342d9e5562b8f76f373a8c47a2ddddf9e00; first=0x0210 0x0000 0x9401 0x9402 0x0210 0x0000 0x9401 0x9402; last=0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff` | FDRI configuration-data write, 130 16-bit words |
| 247 | 100176 | `0x0008 0xea25` | AUTO_CRC | CHECK | CRC | 2 | `0x0008ea25` | 32-bit automatic CRC value following FDRI data |
| 248 | 100180 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0101 0x0018` | FAR_MAJ=0x0101, FAR_MIN=0x0018 |
| 249 | 100186 | `0x5060 0x0000 0x0082` | TYPE2 | WRITE | FDRI | 130 | `sha256=797e0f305aef5fae1b963009fca46070fccec15f32fe4a3758e1a83d99ce1d96; first=0x0000 0x6020 0x0406 0x0000 0x0000 0x6020 0x0406 0x0000; last=0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff` | FDRI configuration-data write, 130 16-bit words |
| 250 | 100452 | `0x0000 0x3372` | AUTO_CRC | CHECK | CRC | 2 | `0x00003372` | 32-bit automatic CRC value following FDRI data |
| 251 | 100456 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0101 0x001b` | FAR_MAJ=0x0101, FAR_MIN=0x001b |
| 252 | 100462 | `0x5060 0x0000 0x15d6` | TYPE2 | WRITE | FDRI | 5590 | `sha256=3df1ea0b36fffc5728b957c8c8982774283517d119266127977b4c0dac51e931; first=0x0000 0x0004 0x0008 0x8002 0x0000 0x0004 0x0008 0x8002; last=0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff` | FDRI configuration-data write, 5590 16-bit words |
| 253 | 111648 | `0x0001 0xa81a` | AUTO_CRC | CHECK | CRC | 2 | `0x0001a81a` | 32-bit automatic CRC value following FDRI data |
| 254 | 111652 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0104 0x0017` | FAR_MAJ=0x0104, FAR_MIN=0x0017 |
| 255 | 111658 | `0x5060 0x0000 0x0041` | TYPE2 | WRITE | FDRI | 65 | `sha256=9aec8873bee66a459e8944fb89ceba0677f83fa6ef0f88c7e718a496af684d0e; first=0x757b 0x0000 0x0000 0x0000 0x0000 0x0000 0x0000 0x0000; last=0x0000 0x0000 0x0000 0x0000 0x0000 0x0000 0x0000 0xdeae` | FDRI configuration-data write, 65 16-bit words |
| 256 | 111794 | `0x0022 0x57f0` | AUTO_CRC | CHECK | CRC | 2 | `0x002257f0` | 32-bit automatic CRC value following FDRI data |
| 257 | 111798 | `0x30a1` | TYPE1 | WRITE | CMD | 1 | `0x0002` | CMD MFW |
| 258 | 111802 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 259 | 111804 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 260 | 111806 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 261 | 111808 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 262 | 111810 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 263 | 111812 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 264 | 111814 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 265 | 111816 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 266 | 111818 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 267 | 111828 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0116 0x0017` | FAR_MAJ=0x0116, FAR_MIN=0x0017 |
| 268 | 111834 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 269 | 111844 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0104 0x0018` | FAR_MAJ=0x0104, FAR_MIN=0x0018 |
| 270 | 111850 | `0x30a1` | TYPE1 | WRITE | CMD | 1 | `0x0001` | CMD WCFG |
| 271 | 111854 | `0x5060 0x0000 0x0041` | TYPE2 | WRITE | FDRI | 65 | `sha256=94b16fe4e014bcb7f890583050b7559bb3f13da289f760b29e392e063bbecced; first=0x61e6 0x03c0 0x0000 0x0000 0x0000 0x02b1 0xe000 0x0000; last=0x0000 0x0000 0x0d40 0x0000 0x0000 0x0000 0x03c0 0x6306` | FDRI configuration-data write, 65 16-bit words |
| 272 | 111990 | `0x003d 0x7f18` | AUTO_CRC | CHECK | CRC | 2 | `0x003d7f18` | 32-bit automatic CRC value following FDRI data |
| 273 | 111994 | `0x30a1` | TYPE1 | WRITE | CMD | 1 | `0x0002` | CMD MFW |
| 274 | 111998 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 275 | 112000 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 276 | 112002 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 277 | 112004 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 278 | 112006 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 279 | 112008 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 280 | 112010 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 281 | 112012 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 282 | 112014 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 283 | 112024 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0116 0x0018` | FAR_MAJ=0x0116, FAR_MIN=0x0018 |
| 284 | 112030 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 285 | 112040 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0105 0x0000` | FAR_MAJ=0x0105, FAR_MIN=0x0000 |
| 286 | 112046 | `0x30a1` | TYPE1 | WRITE | CMD | 1 | `0x0001` | CMD WCFG |
| 287 | 112050 | `0x5060 0x0000 0x1513` | TYPE2 | WRITE | FDRI | 5395 | `sha256=8ca3e50e87ca58b2109890c82e3d9658de499d9ed667a0b3b9777c2a2f7a307d; first=0x0400 0x0000 0x0000 0x0400 0x0080 0x0040 0x0008 0x0020; last=0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff` | FDRI configuration-data write, 5395 16-bit words |
| 288 | 122846 | `0x0001 0x448d` | AUTO_CRC | CHECK | CRC | 2 | `0x0001448d` | 32-bit automatic CRC value following FDRI data |
| 289 | 122850 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0107 0x0016` | FAR_MAJ=0x0107, FAR_MIN=0x0016 |
| 290 | 122856 | `0x5060 0x0000 0x5b68` | TYPE2 | WRITE | FDRI | 23400 | `sha256=5c687b92c43efa47d02e285b183b6b7cd3bc0d01e4f6116b91192bc406ecd182; first=0x0000 0x0000 0x0000 0x1010 0x4000 0x0000 0x0000 0x0000; last=0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff` | FDRI configuration-data write, 23400 16-bit words |
| 291 | 169662 | `0x0039 0x77f7` | AUTO_CRC | CHECK | CRC | 2 | `0x003977f7` | 32-bit automatic CRC value following FDRI data |
| 292 | 169666 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0113 0x0016` | FAR_MAJ=0x0113, FAR_MIN=0x0016 |
| 293 | 169672 | `0x5060 0x0000 0x1595` | TYPE2 | WRITE | FDRI | 5525 | `sha256=115654edb215bcf0ff1d67f282fa0d1df137405b4207bfbf0c9fdb2884333d2d; first=0x0000 0x0000 0x0000 0x0030 0x0000 0x0000 0x0000 0x0000; last=0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff` | FDRI configuration-data write, 5525 16-bit words |
| 294 | 180728 | `0x0031 0xa7cd` | AUTO_CRC | CHECK | CRC | 2 | `0x0031a7cd` | 32-bit automatic CRC value following FDRI data |
| 295 | 180732 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0117 0x0000` | FAR_MAJ=0x0117, FAR_MIN=0x0000 |
| 296 | 180738 | `0x5060 0x0000 0x1185` | TYPE2 | WRITE | FDRI | 4485 | `sha256=beee1b0d9b1b4e3014ce0bfa51e257bb623be68df273b418192a1deba461fa12; first=0x0000 0x0000 0x0080 0x2009 0x2008 0x4180 0x0140 0x0110; last=0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff` | FDRI configuration-data write, 4485 16-bit words |
| 297 | 189714 | `0x0039 0xe5d2` | AUTO_CRC | CHECK | CRC | 2 | `0x0039e5d2` | 32-bit automatic CRC value following FDRI data |
| 298 | 189718 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0119 0x0008` | FAR_MAJ=0x0119, FAR_MIN=0x0008 |
| 299 | 189724 | `0x5060 0x0000 0x0249` | TYPE2 | WRITE | FDRI | 585 | `sha256=61ae0828608926db82e4847d249adfaf2837ad4ecffa0cb8f77def282d17ab53; first=0x0080 0x0000 0x0000 0x0000 0x0000 0x0000 0x0000 0x0000; last=0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff` | FDRI configuration-data write, 585 16-bit words |
| 300 | 190900 | `0x0001 0x98fd` | AUTO_CRC | CHECK | CRC | 2 | `0x000198fd` | 32-bit automatic CRC value following FDRI data |
| 301 | 190904 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0119 0x0012` | FAR_MAJ=0x0119, FAR_MIN=0x0012 |
| 302 | 190910 | `0x5060 0x0000 0x0104` | TYPE2 | WRITE | FDRI | 260 | `sha256=0ab08ede2cff936131d106dfd306eff47ae5ec0a2daa70ba191b18672b26db53; first=0x0040 0x0000 0x0000 0x0000 0x0000 0x0000 0x0000 0x0000; last=0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff` | FDRI configuration-data write, 260 16-bit words |
| 303 | 191436 | `0x0035 0x5845` | AUTO_CRC | CHECK | CRC | 2 | `0x00355845` | 32-bit automatic CRC value following FDRI data |
| 304 | 191440 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0119 0x0016` | FAR_MAJ=0x0119, FAR_MIN=0x0016 |
| 305 | 191446 | `0x5060 0x0000 0x0104` | TYPE2 | WRITE | FDRI | 260 | `sha256=7e7baccbc945ad88d614a2166f8519ae94bf5fc1fa11e6babf0d58aa6aec7c00; first=0x581c 0x3589 0x0001 0x0000 0x0010 0x0000 0x0000 0x0000; last=0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff` | FDRI configuration-data write, 260 16-bit words |
| 306 | 191972 | `0x001c 0xf685` | AUTO_CRC | CHECK | CRC | 2 | `0x001cf685` | 32-bit automatic CRC value following FDRI data |
| 307 | 191976 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0119 0x001b` | FAR_MAJ=0x0119, FAR_MIN=0x001b |
| 308 | 191982 | `0x5060 0x0000 0x02cb` | TYPE2 | WRITE | FDRI | 715 | `sha256=dc37d47c6c035d5fa222bd9fb40636e3c55e45d3a26d2ab1ec0e1c1345a0ea95; first=0x0010 0x08b0 0x0000 0x0000 0x0000 0x0004 0x0000 0x0000; last=0x0000 0x0000 0x0000 0x0000 0x0000 0x0000 0x0000 0x0000` | FDRI configuration-data write, 715 16-bit words |
| 309 | 193418 | `0x0015 0xd301` | AUTO_CRC | CHECK | CRC | 2 | `0x0015d301` | 32-bit automatic CRC value following FDRI data |
| 310 | 193422 | `0x30a1` | TYPE1 | WRITE | CMD | 1 | `0x0002` | CMD MFW |
| 311 | 193426 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 312 | 193428 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 313 | 193430 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 314 | 193432 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 315 | 193434 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 316 | 193436 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 317 | 193438 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 318 | 193440 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 319 | 193442 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 320 | 193452 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0201 0x0011` | FAR_MAJ=0x0201, FAR_MIN=0x0011 |
| 321 | 193458 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 322 | 193468 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0201 0x0013` | FAR_MAJ=0x0201, FAR_MIN=0x0013 |
| 323 | 193474 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 324 | 193484 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0201 0x0015` | FAR_MAJ=0x0201, FAR_MIN=0x0015 |
| 325 | 193490 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 326 | 193500 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0201 0x0017` | FAR_MAJ=0x0201, FAR_MIN=0x0017 |
| 327 | 193506 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 328 | 193516 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0201 0x0019` | FAR_MAJ=0x0201, FAR_MIN=0x0019 |
| 329 | 193522 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 330 | 193532 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0201 0x001a` | FAR_MAJ=0x0201, FAR_MIN=0x001a |
| 331 | 193538 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 332 | 193548 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0203 0x0017` | FAR_MAJ=0x0203, FAR_MIN=0x0017 |
| 333 | 193554 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 334 | 193564 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0204 0x0015` | FAR_MAJ=0x0204, FAR_MIN=0x0015 |
| 335 | 193570 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 336 | 193580 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0204 0x0016` | FAR_MAJ=0x0204, FAR_MIN=0x0016 |
| 337 | 193586 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 338 | 193596 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0206 0x0017` | FAR_MAJ=0x0206, FAR_MIN=0x0017 |
| 339 | 193602 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 340 | 193612 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0207 0x0015` | FAR_MAJ=0x0207, FAR_MIN=0x0015 |
| 341 | 193618 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 342 | 193628 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x020c 0x001e` | FAR_MAJ=0x020c, FAR_MIN=0x001e |
| 343 | 193634 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 344 | 193644 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0213 0x0015` | FAR_MAJ=0x0213, FAR_MIN=0x0015 |
| 345 | 193650 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 346 | 193660 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0216 0x0015` | FAR_MAJ=0x0216, FAR_MIN=0x0015 |
| 347 | 193666 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 348 | 193676 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0216 0x0016` | FAR_MAJ=0x0216, FAR_MIN=0x0016 |
| 349 | 193682 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 350 | 193692 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0219 0x0002` | FAR_MAJ=0x0219, FAR_MIN=0x0002 |
| 351 | 193698 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 352 | 193708 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0219 0x000e` | FAR_MAJ=0x0219, FAR_MIN=0x000e |
| 353 | 193714 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 354 | 193724 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0219 0x000f` | FAR_MAJ=0x0219, FAR_MIN=0x000f |
| 355 | 193730 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 356 | 193740 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0219 0x0010` | FAR_MAJ=0x0219, FAR_MIN=0x0010 |
| 357 | 193746 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 358 | 193756 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0219 0x0011` | FAR_MAJ=0x0219, FAR_MIN=0x0011 |
| 359 | 193762 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 360 | 193772 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0219 0x0015` | FAR_MAJ=0x0219, FAR_MIN=0x0015 |
| 361 | 193778 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 362 | 193788 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0219 0x0019` | FAR_MAJ=0x0219, FAR_MIN=0x0019 |
| 363 | 193794 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 364 | 193804 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0219 0x001a` | FAR_MAJ=0x0219, FAR_MIN=0x001a |
| 365 | 193810 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 366 | 193820 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0201 0x0002` | FAR_MAJ=0x0201, FAR_MIN=0x0002 |
| 367 | 193826 | `0x30a1` | TYPE1 | WRITE | CMD | 1 | `0x0001` | CMD WCFG |
| 368 | 193830 | `0x5060 0x0000 0x0410` | TYPE2 | WRITE | FDRI | 1040 | `sha256=b670b13efdc310bd972888bbb1735229f5f5b96579bfb3725ddd6f575146e207; first=0x0000 0x0000 0x0000 0x0004 0x1000 0x0000 0x0000 0x0000; last=0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff` | FDRI configuration-data write, 1040 16-bit words |
| 369 | 195916 | `0x0030 0x2da8` | AUTO_CRC | CHECK | CRC | 2 | `0x00302da8` | 32-bit automatic CRC value following FDRI data |
| 370 | 195920 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0201 0x0012` | FAR_MAJ=0x0201, FAR_MIN=0x0012 |
| 371 | 195926 | `0x5060 0x0000 0x0082` | TYPE2 | WRITE | FDRI | 130 | `sha256=15cc6bb531ef0762ba307ae6737575b70c59ee6a7244fc74f2a7c7100be09e59; first=0x0000 0x0000 0x0000 0x0000 0x0000 0x0000 0x0000 0x0000; last=0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff` | FDRI configuration-data write, 130 16-bit words |
| 372 | 196192 | `0x0007 0x31ff` | AUTO_CRC | CHECK | CRC | 2 | `0x000731ff` | 32-bit automatic CRC value following FDRI data |
| 373 | 196196 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0201 0x0014` | FAR_MAJ=0x0201, FAR_MIN=0x0014 |
| 374 | 196202 | `0x5060 0x0000 0x0082` | TYPE2 | WRITE | FDRI | 130 | `sha256=4bdc936376a6e9fc97cd856435f52a979b967806bb2874ae542fbc402cf722dd; first=0x0000 0x0000 0x0000 0x0000 0x0000 0x0000 0x0000 0x0000; last=0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff` | FDRI configuration-data write, 130 16-bit words |
| 375 | 196468 | `0x002f 0x2e51` | AUTO_CRC | CHECK | CRC | 2 | `0x002f2e51` | 32-bit automatic CRC value following FDRI data |
| 376 | 196472 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0201 0x0016` | FAR_MAJ=0x0201, FAR_MIN=0x0016 |
| 377 | 196478 | `0x5060 0x0000 0x0082` | TYPE2 | WRITE | FDRI | 130 | `sha256=b56e427e47e78e2dde326534da457931f4578af9d4b1aece4bce5567cc832a46; first=0x0000 0x0000 0x0000 0x0000 0x0000 0x0000 0x0000 0x0000; last=0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff` | FDRI configuration-data write, 130 16-bit words |
| 378 | 196744 | `0x0003 0xa4c0` | AUTO_CRC | CHECK | CRC | 2 | `0x0003a4c0` | 32-bit automatic CRC value following FDRI data |
| 379 | 196748 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0201 0x0018` | FAR_MAJ=0x0201, FAR_MIN=0x0018 |
| 380 | 196754 | `0x5060 0x0000 0x0082` | TYPE2 | WRITE | FDRI | 130 | `sha256=26ce369c2988edb2dfd8036362f7eb37470a79a6b3c53e7b56e626136ba0d3a1; first=0x0000 0x0000 0x0000 0x0000 0x0000 0x0000 0x0000 0x0000; last=0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff` | FDRI configuration-data write, 130 16-bit words |
| 381 | 197020 | `0x0028 0x4220` | AUTO_CRC | CHECK | CRC | 2 | `0x00284220` | 32-bit automatic CRC value following FDRI data |
| 382 | 197024 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0201 0x001b` | FAR_MAJ=0x0201, FAR_MIN=0x001b |
| 383 | 197030 | `0x5060 0x0000 0x0e79` | TYPE2 | WRITE | FDRI | 3705 | `sha256=35b01b34704895ae370c9e83c20bfaeeb83bdc5490f43ee6f078be8e8e0a2a4e; first=0x0000 0x0000 0x0000 0x0000 0x0000 0x0000 0x0000 0x0000; last=0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff` | FDRI configuration-data write, 3705 16-bit words |
| 384 | 204446 | `0x003d 0xcab6` | AUTO_CRC | CHECK | CRC | 2 | `0x003dcab6` | 32-bit automatic CRC value following FDRI data |
| 385 | 204450 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0203 0x0018` | FAR_MAJ=0x0203, FAR_MIN=0x0018 |
| 386 | 204456 | `0x5060 0x0000 0x075d` | TYPE2 | WRITE | FDRI | 1885 | `sha256=fa1e43454f0d87675e4d0397c4848361c8aebcb745b89ae12221a388dde31d0e; first=0x0000 0x00ff 0x0000 0x0f0f 0x0000 0x00ff 0x0000 0x0f0f; last=0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff` | FDRI configuration-data write, 1885 16-bit words |
| 387 | 208232 | `0x0020 0x3d18` | AUTO_CRC | CHECK | CRC | 2 | `0x00203d18` | 32-bit automatic CRC value following FDRI data |
| 388 | 208236 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0204 0x0017` | FAR_MAJ=0x0204, FAR_MIN=0x0017 |
| 389 | 208242 | `0x5060 0x0000 0x0041` | TYPE2 | WRITE | FDRI | 65 | `sha256=9aec8873bee66a459e8944fb89ceba0677f83fa6ef0f88c7e718a496af684d0e; first=0x757b 0x0000 0x0000 0x0000 0x0000 0x0000 0x0000 0x0000; last=0x0000 0x0000 0x0000 0x0000 0x0000 0x0000 0x0000 0xdeae` | FDRI configuration-data write, 65 16-bit words |
| 390 | 208378 | `0x0034 0x4c4a` | AUTO_CRC | CHECK | CRC | 2 | `0x00344c4a` | 32-bit automatic CRC value following FDRI data |
| 391 | 208382 | `0x30a1` | TYPE1 | WRITE | CMD | 1 | `0x0002` | CMD MFW |
| 392 | 208386 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 393 | 208388 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 394 | 208390 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 395 | 208392 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 396 | 208394 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 397 | 208396 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 398 | 208398 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 399 | 208400 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 400 | 208402 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 401 | 208412 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0216 0x0017` | FAR_MAJ=0x0216, FAR_MIN=0x0017 |
| 402 | 208418 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 403 | 208428 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0204 0x0018` | FAR_MAJ=0x0204, FAR_MIN=0x0018 |
| 404 | 208434 | `0x30a1` | TYPE1 | WRITE | CMD | 1 | `0x0001` | CMD WCFG |
| 405 | 208438 | `0x5060 0x0000 0x0df7` | TYPE2 | WRITE | FDRI | 3575 | `sha256=b9ff906164a142b03c41ff298ff88d7c02147c6fed4f4f61e287b26069bcdea8; first=0x61e6 0x03c0 0x0000 0x0000 0x0000 0x02b1 0xe000 0x0000; last=0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff` | FDRI configuration-data write, 3575 16-bit words |
| 406 | 215594 | `0x001d 0xc134` | AUTO_CRC | CHECK | CRC | 2 | `0x001dc134` | 32-bit automatic CRC value following FDRI data |
| 407 | 215598 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0206 0x0018` | FAR_MAJ=0x0206, FAR_MIN=0x0018 |
| 408 | 215604 | `0x5060 0x0000 0x075d` | TYPE2 | WRITE | FDRI | 1885 | `sha256=85beef5fd922c0f80e062429ab432292126e65580c7626caad8d08700a7b5415; first=0x1020 0x0804 0x0000 0x8214 0x0000 0x0000 0x0000 0x0000; last=0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff` | FDRI configuration-data write, 1885 16-bit words |
| 409 | 219380 | `0x0002 0x0f3a` | AUTO_CRC | CHECK | CRC | 2 | `0x00020f3a` | 32-bit automatic CRC value following FDRI data |
| 410 | 219384 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0207 0x0016` | FAR_MAJ=0x0207, FAR_MIN=0x0016 |
| 411 | 219390 | `0x5060 0x0000 0x275b` | TYPE2 | WRITE | FDRI | 10075 | `sha256=2ab7cb33bedacfd23c41195de6c3d61fd3435f4a9793fe96a665a0a8b4ca1d27; first=0x0000 0x0000 0x0000 0x0030 0x0000 0x0000 0x0000 0x0000; last=0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff` | FDRI configuration-data write, 10075 16-bit words |
| 412 | 239546 | `0x001e 0x3980` | AUTO_CRC | CHECK | CRC | 2 | `0x001e3980` | 32-bit automatic CRC value following FDRI data |
| 413 | 239550 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x020d 0x0000` | FAR_MAJ=0x020d, FAR_MIN=0x0000 |
| 414 | 239556 | `0x5060 0x0000 0x340d` | TYPE2 | WRITE | FDRI | 13325 | `sha256=1923c73e8b70ae43bcb46b1adb9a262ddee7f4daa4a9cb3408c11adb8fad57e9; first=0x0000 0x2000 0x2000 0x2000 0x0011 0x1005 0x1000 0x1000; last=0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff` | FDRI configuration-data write, 13325 16-bit words |
| 415 | 266212 | `0x002d 0xc10a` | AUTO_CRC | CHECK | CRC | 2 | `0x002dc10a` | 32-bit automatic CRC value following FDRI data |
| 416 | 266216 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0213 0x0016` | FAR_MAJ=0x0213, FAR_MIN=0x0016 |
| 417 | 266222 | `0x5060 0x0000 0x1595` | TYPE2 | WRITE | FDRI | 5525 | `sha256=fec4527bf5307901ac920da038bf5a9b023b2698301c909f59c5e878b33ad6c6; first=0x0000 0x0000 0x0000 0x0030 0x0000 0x0000 0x0000 0x0000; last=0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff` | FDRI configuration-data write, 5525 16-bit words |
| 418 | 277278 | `0x0036 0x3212` | AUTO_CRC | CHECK | CRC | 2 | `0x00363212` | 32-bit automatic CRC value following FDRI data |
| 419 | 277282 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0216 0x0018` | FAR_MAJ=0x0216, FAR_MIN=0x0018 |
| 420 | 277288 | `0x5060 0x0000 0x1081` | TYPE2 | WRITE | FDRI | 4225 | `sha256=6f9e94d5fe321013b5fdf34a08500acee7c773e8c2854d4df54610d416f8d6df; first=0x6126 0x03c0 0x0000 0x0000 0x0000 0x02b1 0xe000 0x0000; last=0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff` | FDRI configuration-data write, 4225 16-bit words |
| 421 | 285744 | `0x0026 0xe2c3` | AUTO_CRC | CHECK | CRC | 2 | `0x0026e2c3` | 32-bit automatic CRC value following FDRI data |
| 422 | 285748 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0219 0x0003` | FAR_MAJ=0x0219, FAR_MIN=0x0003 |
| 423 | 285754 | `0x5060 0x0000 0x030c` | TYPE2 | WRITE | FDRI | 780 | `sha256=464f0deb429a95fc922218df18bcdf9a6902efec2d5a98f26c6ca6a0a3e83706; first=0x0040 0x0000 0x0000 0x0000 0x0000 0x0000 0x0000 0x0000; last=0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff` | FDRI configuration-data write, 780 16-bit words |
| 424 | 287320 | `0x0003 0xcb7a` | AUTO_CRC | CHECK | CRC | 2 | `0x0003cb7a` | 32-bit automatic CRC value following FDRI data |
| 425 | 287324 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0219 0x0012` | FAR_MAJ=0x0219, FAR_MIN=0x0012 |
| 426 | 287330 | `0x5060 0x0000 0x0104` | TYPE2 | WRITE | FDRI | 260 | `sha256=c155ec6c9ecb58905e1cd5470a85f64e8a9d09a8fc1250c38c2cd6881f51d313; first=0x0000 0x0000 0x0000 0x0000 0x0000 0x0000 0x0000 0x0000; last=0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff` | FDRI configuration-data write, 260 16-bit words |
| 427 | 287856 | `0x003e 0x77b6` | AUTO_CRC | CHECK | CRC | 2 | `0x003e77b6` | 32-bit automatic CRC value following FDRI data |
| 428 | 287860 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0219 0x0016` | FAR_MAJ=0x0219, FAR_MIN=0x0016 |
| 429 | 287866 | `0x5060 0x0000 0x0104` | TYPE2 | WRITE | FDRI | 260 | `sha256=ae7bc83dabe558679575b138c43fcdfe82b31397c0dbdf9bb853cbe0e085b380; first=0x0000 0x0000 0x0000 0x0000 0x0000 0x0000 0x0000 0x0000; last=0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff` | FDRI configuration-data write, 260 16-bit words |
| 430 | 288392 | `0x0015 0x99ea` | AUTO_CRC | CHECK | CRC | 2 | `0x001599ea` | 32-bit automatic CRC value following FDRI data |
| 431 | 288396 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0219 0x001b` | FAR_MAJ=0x0219, FAR_MIN=0x001b |
| 432 | 288402 | `0x5060 0x0000 0x03cf` | TYPE2 | WRITE | FDRI | 975 | `sha256=650c945d52beb23964a964d69ccdea09a90b57ee017ba46c448936536fac40d6; first=0x0000 0x0000 0x0000 0x0000 0x0000 0x0000 0x0000 0x0000; last=0x0000 0x0000 0x0000 0x0000 0x0000 0x0000 0x0000 0x0000` | FDRI configuration-data write, 975 16-bit words |
| 433 | 290358 | `0x001d 0x4390` | AUTO_CRC | CHECK | CRC | 2 | `0x001d4390` | 32-bit automatic CRC value following FDRI data |
| 434 | 290362 | `0x30a1` | TYPE1 | WRITE | CMD | 1 | `0x0002` | CMD MFW |
| 435 | 290366 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 436 | 290368 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 437 | 290370 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 438 | 290372 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 439 | 290374 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 440 | 290376 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 441 | 290378 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 442 | 290380 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 443 | 290382 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 444 | 290392 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0301 0x0015` | FAR_MAJ=0x0301, FAR_MIN=0x0015 |
| 445 | 290398 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 446 | 290408 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0301 0x0019` | FAR_MAJ=0x0301, FAR_MIN=0x0019 |
| 447 | 290414 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 448 | 290424 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0301 0x001a` | FAR_MAJ=0x0301, FAR_MIN=0x001a |
| 449 | 290430 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 450 | 290440 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0304 0x0015` | FAR_MAJ=0x0304, FAR_MIN=0x0015 |
| 451 | 290446 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 452 | 290456 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0304 0x0016` | FAR_MAJ=0x0304, FAR_MIN=0x0016 |
| 453 | 290462 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 454 | 290472 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0306 0x0017` | FAR_MAJ=0x0306, FAR_MIN=0x0017 |
| 455 | 290478 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 456 | 290488 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0307 0x0015` | FAR_MAJ=0x0307, FAR_MIN=0x0015 |
| 457 | 290494 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 458 | 290504 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0309 0x0017` | FAR_MAJ=0x0309, FAR_MIN=0x0017 |
| 459 | 290510 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 460 | 290520 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x030c 0x001e` | FAR_MAJ=0x030c, FAR_MIN=0x001e |
| 461 | 290526 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 462 | 290536 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x030f 0x0017` | FAR_MAJ=0x030f, FAR_MIN=0x0017 |
| 463 | 290542 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 464 | 290552 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0313 0x0015` | FAR_MAJ=0x0313, FAR_MIN=0x0015 |
| 465 | 290558 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 466 | 290568 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0316 0x0015` | FAR_MAJ=0x0316, FAR_MIN=0x0015 |
| 467 | 290574 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 468 | 290584 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0316 0x0016` | FAR_MAJ=0x0316, FAR_MIN=0x0016 |
| 469 | 290590 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 470 | 290600 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0319 0x0002` | FAR_MAJ=0x0319, FAR_MIN=0x0002 |
| 471 | 290606 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 472 | 290616 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0319 0x0007` | FAR_MAJ=0x0319, FAR_MIN=0x0007 |
| 473 | 290622 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 474 | 290632 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0319 0x000b` | FAR_MAJ=0x0319, FAR_MIN=0x000b |
| 475 | 290638 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 476 | 290648 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0319 0x0010` | FAR_MAJ=0x0319, FAR_MIN=0x0010 |
| 477 | 290654 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 478 | 290664 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0319 0x0011` | FAR_MAJ=0x0319, FAR_MIN=0x0011 |
| 479 | 290670 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 480 | 290680 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0319 0x0015` | FAR_MAJ=0x0319, FAR_MIN=0x0015 |
| 481 | 290686 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 482 | 290696 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0319 0x0019` | FAR_MAJ=0x0319, FAR_MIN=0x0019 |
| 483 | 290702 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 484 | 290712 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0319 0x001a` | FAR_MAJ=0x0319, FAR_MIN=0x001a |
| 485 | 290718 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 486 | 290728 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0301 0x0006` | FAR_MAJ=0x0301, FAR_MIN=0x0006 |
| 487 | 290734 | `0x30a1` | TYPE1 | WRITE | CMD | 1 | `0x0001` | CMD WCFG |
| 488 | 290738 | `0x5060 0x0000 0x0410` | TYPE2 | WRITE | FDRI | 1040 | `sha256=48748230089a0a730e2b5c5e1bf1c35a82d98bc95c54cfe97294c77bb2a836a0; first=0x0000 0x0000 0x0000 0x0000 0x0000 0x0000 0x0000 0x0000; last=0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff` | FDRI configuration-data write, 1040 16-bit words |
| 489 | 292824 | `0x002b 0x14a3` | AUTO_CRC | CHECK | CRC | 2 | `0x002b14a3` | 32-bit automatic CRC value following FDRI data |
| 490 | 292828 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0301 0x0016` | FAR_MAJ=0x0301, FAR_MIN=0x0016 |
| 491 | 292834 | `0x5060 0x0000 0x0104` | TYPE2 | WRITE | FDRI | 260 | `sha256=f34ba12b9ce681d2014558856031ad4a510a1b30c1f6d0d12ec1c7f6a31b3e4b; first=0x0000 0x0000 0x0000 0x0000 0x0010 0x0000 0x0001 0x0000; last=0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff` | FDRI configuration-data write, 260 16-bit words |
| 492 | 293360 | `0x0036 0x8848` | AUTO_CRC | CHECK | CRC | 2 | `0x00368848` | 32-bit automatic CRC value following FDRI data |
| 493 | 293364 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0301 0x001b` | FAR_MAJ=0x0301, FAR_MIN=0x001b |
| 494 | 293370 | `0x5060 0x0000 0x15d6` | TYPE2 | WRITE | FDRI | 5590 | `sha256=6eff5be92750db4cb124647ca787aa9c098d6cb728f1b5bc687d180ff84b0433; first=0x0000 0x0000 0x0000 0x0000 0x0000 0x0004 0x0c08 0x8c02; last=0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff` | FDRI configuration-data write, 5590 16-bit words |
| 495 | 304556 | `0x0038 0x1402` | AUTO_CRC | CHECK | CRC | 2 | `0x00381402` | 32-bit automatic CRC value following FDRI data |
| 496 | 304560 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0304 0x0017` | FAR_MAJ=0x0304, FAR_MIN=0x0017 |
| 497 | 304566 | `0x5060 0x0000 0x0041` | TYPE2 | WRITE | FDRI | 65 | `sha256=9aec8873bee66a459e8944fb89ceba0677f83fa6ef0f88c7e718a496af684d0e; first=0x757b 0x0000 0x0000 0x0000 0x0000 0x0000 0x0000 0x0000; last=0x0000 0x0000 0x0000 0x0000 0x0000 0x0000 0x0000 0xdeae` | FDRI configuration-data write, 65 16-bit words |
| 498 | 304702 | `0x0012 0xd314` | AUTO_CRC | CHECK | CRC | 2 | `0x0012d314` | 32-bit automatic CRC value following FDRI data |
| 499 | 304706 | `0x30a1` | TYPE1 | WRITE | CMD | 1 | `0x0002` | CMD MFW |
| 500 | 304710 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 501 | 304712 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 502 | 304714 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 503 | 304716 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 504 | 304718 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 505 | 304720 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 506 | 304722 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 507 | 304724 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 508 | 304726 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 509 | 304736 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0316 0x0017` | FAR_MAJ=0x0316, FAR_MIN=0x0017 |
| 510 | 304742 | `0x3364` | TYPE1 | WRITE | MFWR | 4 | `0x0000 0x0000 0x0000 0x0000` | WRITE 4 word(s) to MFWR |
| 511 | 304752 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0304 0x0018` | FAR_MAJ=0x0304, FAR_MIN=0x0018 |
| 512 | 304758 | `0x30a1` | TYPE1 | WRITE | CMD | 1 | `0x0001` | CMD WCFG |
| 513 | 304762 | `0x5060 0x0000 0x0df7` | TYPE2 | WRITE | FDRI | 3575 | `sha256=7ed1838ff194a62653ccf753d966de593ecb64a525bf3eb1ea633990e140c551; first=0x61e6 0x03c0 0x0000 0x0000 0x0000 0x02b1 0xe000 0x0000; last=0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff` | FDRI configuration-data write, 3575 16-bit words |
| 514 | 311918 | `0x0039 0x3c45` | AUTO_CRC | CHECK | CRC | 2 | `0x00393c45` | 32-bit automatic CRC value following FDRI data |
| 515 | 311922 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0306 0x0018` | FAR_MAJ=0x0306, FAR_MIN=0x0018 |
| 516 | 311928 | `0x5060 0x0000 0x075d` | TYPE2 | WRITE | FDRI | 1885 | `sha256=5603749c98c4f185387554c5342a8e752a3ff20e154fe4cf6fe29ad03f7de03e; first=0x0000 0x0000 0x0000 0x0000 0x0000 0x0000 0x0000 0x0000; last=0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff` | FDRI configuration-data write, 1885 16-bit words |
| 517 | 315704 | `0x001f 0xa432` | AUTO_CRC | CHECK | CRC | 2 | `0x001fa432` | 32-bit automatic CRC value following FDRI data |
| 518 | 315708 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0307 0x0016` | FAR_MAJ=0x0307, FAR_MIN=0x0016 |
| 519 | 315714 | `0x5060 0x0000 0x0e38` | TYPE2 | WRITE | FDRI | 3640 | `sha256=62f9b4872c7e895099a4a2c85b1293e1f95c7d23a88db3264506245e5e3a07f4; first=0x0000 0x0000 0x0000 0x1010 0x4000 0x0000 0x0000 0x0000; last=0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff` | FDRI configuration-data write, 3640 16-bit words |
| 520 | 323000 | `0x0005 0x2035` | AUTO_CRC | CHECK | CRC | 2 | `0x00052035` | 32-bit automatic CRC value following FDRI data |
| 521 | 323004 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0309 0x0018` | FAR_MAJ=0x0309, FAR_MIN=0x0018 |
| 522 | 323010 | `0x5060 0x0000 0x1923` | TYPE2 | WRITE | FDRI | 6435 | `sha256=6e4f4ff62d7e51cba1e731ea18de90a2861bf4cc7493aac0a5ab0bd8ed11bb32; first=0x0000 0x0000 0x0000 0x0000 0x0000 0x0000 0x0000 0x0000; last=0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff` | FDRI configuration-data write, 6435 16-bit words |
| 523 | 335886 | `0x001e 0x2c99` | AUTO_CRC | CHECK | CRC | 2 | `0x001e2c99` | 32-bit automatic CRC value following FDRI data |
| 524 | 335890 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x030d 0x0000` | FAR_MAJ=0x030d, FAR_MIN=0x0000 |
| 525 | 335896 | `0x5060 0x0000 0x1595` | TYPE2 | WRITE | FDRI | 5525 | `sha256=08fbdedea15eac4959c587374665ff5e562aaad9045405fd0049537908036813; first=0x0000 0x0000 0x0000 0xa000 0x0000 0x0000 0x0000 0x0000; last=0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff` | FDRI configuration-data write, 5525 16-bit words |
| 526 | 346952 | `0x0025 0xa440` | AUTO_CRC | CHECK | CRC | 2 | `0x0025a440` | 32-bit automatic CRC value following FDRI data |
| 527 | 346956 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x030f 0x0018` | FAR_MAJ=0x030f, FAR_MIN=0x0018 |
| 528 | 346962 | `0x5060 0x0000 0x1e78` | TYPE2 | WRITE | FDRI | 7800 | `sha256=0f1dc34bb61691df3676c7c692ba1b210c5abd86c1eac72d3f4022d7dec50043; first=0x6f06 0x6f06 0xf6f6 0x60f6 0xffff 0x9999 0xffff 0x0000; last=0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff` | FDRI configuration-data write, 7800 16-bit words |
| 529 | 362568 | `0x003c 0xb004` | AUTO_CRC | CHECK | CRC | 2 | `0x003cb004` | 32-bit automatic CRC value following FDRI data |
| 530 | 362572 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0313 0x0016` | FAR_MAJ=0x0313, FAR_MIN=0x0016 |
| 531 | 362578 | `0x5060 0x0000 0x1595` | TYPE2 | WRITE | FDRI | 5525 | `sha256=b8fe16d48fc3ce87fc3e8d8e5e314e9dbb5952f4a2da3836466cac7e9792ccfd; first=0x0000 0x0000 0x0000 0x0010 0x0000 0x0000 0x0000 0x0000; last=0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff` | FDRI configuration-data write, 5525 16-bit words |
| 532 | 373634 | `0x002f 0xa984` | AUTO_CRC | CHECK | CRC | 2 | `0x002fa984` | 32-bit automatic CRC value following FDRI data |
| 533 | 373638 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0316 0x0018` | FAR_MAJ=0x0316, FAR_MIN=0x0018 |
| 534 | 373644 | `0x5060 0x0000 0x1081` | TYPE2 | WRITE | FDRI | 4225 | `sha256=43cd05a331e5a2e3661a9754279a3ca639dcbf0f45e87735d4958db2edd30cff; first=0x6126 0x03c0 0x0000 0x0000 0x0000 0x02b1 0xe000 0x0000; last=0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff` | FDRI configuration-data write, 4225 16-bit words |
| 535 | 382100 | `0x0038 0x195b` | AUTO_CRC | CHECK | CRC | 2 | `0x0038195b` | 32-bit automatic CRC value following FDRI data |
| 536 | 382104 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0319 0x0003` | FAR_MAJ=0x0319, FAR_MIN=0x0003 |
| 537 | 382110 | `0x5060 0x0000 0x0145` | TYPE2 | WRITE | FDRI | 325 | `sha256=17fe701f0e65a95d16c179245853db460546cf1848d2cf8b5ac153f4e022a616; first=0x0000 0x0000 0x0000 0x0000 0x0000 0x0000 0x0000 0x0000; last=0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff` | FDRI configuration-data write, 325 16-bit words |
| 538 | 382766 | `0x003c 0x59a3` | AUTO_CRC | CHECK | CRC | 2 | `0x003c59a3` | 32-bit automatic CRC value following FDRI data |
| 539 | 382770 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0319 0x0008` | FAR_MAJ=0x0319, FAR_MIN=0x0008 |
| 540 | 382776 | `0x5060 0x0000 0x0104` | TYPE2 | WRITE | FDRI | 260 | `sha256=21b13bab8489fba00bb98c60783ce72a0703cffdefb4af554cec74ce81723bb8; first=0x0000 0x0000 0x0000 0x0000 0x0000 0x0000 0x0000 0x0000; last=0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff` | FDRI configuration-data write, 260 16-bit words |
| 541 | 383302 | `0x0020 0xd69b` | AUTO_CRC | CHECK | CRC | 2 | `0x0020d69b` | 32-bit automatic CRC value following FDRI data |
| 542 | 383306 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0319 0x000c` | FAR_MAJ=0x0319, FAR_MIN=0x000c |
| 543 | 383312 | `0x5060 0x0000 0x0145` | TYPE2 | WRITE | FDRI | 325 | `sha256=2b9a2250da354152d36b9b4b1ce60421a0abaf582725bfcdcded6ea88801d171; first=0x0000 0x0000 0x0000 0x0000 0x0000 0x0000 0x0000 0x0000; last=0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff` | FDRI configuration-data write, 325 16-bit words |
| 544 | 383968 | `0x0034 0xef12` | AUTO_CRC | CHECK | CRC | 2 | `0x0034ef12` | 32-bit automatic CRC value following FDRI data |
| 545 | 383972 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0319 0x0012` | FAR_MAJ=0x0319, FAR_MIN=0x0012 |
| 546 | 383978 | `0x5060 0x0000 0x0104` | TYPE2 | WRITE | FDRI | 260 | `sha256=244dbd894c3225e615b3a2607d1d808b6367a6bc5c927e830a9f7a6c0ce01d70; first=0x0000 0x0000 0x0000 0x0000 0x0000 0x0000 0x0041 0x0000; last=0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff` | FDRI configuration-data write, 260 16-bit words |
| 547 | 384504 | `0x002e 0x2ec6` | AUTO_CRC | CHECK | CRC | 2 | `0x002e2ec6` | 32-bit automatic CRC value following FDRI data |
| 548 | 384508 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0319 0x0016` | FAR_MAJ=0x0319, FAR_MIN=0x0016 |
| 549 | 384514 | `0x5060 0x0000 0x0104` | TYPE2 | WRITE | FDRI | 260 | `sha256=c0569b665bbb11a244c78b952eb65b7875207957f3ac624dc4faa0ece5d8eaee; first=0x0000 0x0280 0x0000 0x0000 0x0000 0x0000 0x0000 0x0000; last=0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff` | FDRI configuration-data write, 260 16-bit words |
| 550 | 385040 | `0x0003 0xd3d0` | AUTO_CRC | CHECK | CRC | 2 | `0x0003d3d0` | 32-bit automatic CRC value following FDRI data |
| 551 | 385044 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0319 0x001b` | FAR_MAJ=0x0319, FAR_MIN=0x001b |
| 552 | 385050 | `0x5060 0x0000 0x97b6` | TYPE2 | WRITE | FDRI | 38838 | `sha256=49266f11bba6119f8ab492d856c0dc97708c21aeeb98998417a6cba23ec30fa0; first=0x0000 0x0000 0x0000 0x0000 0x0000 0x0000 0x0000 0x0000; last=0x0000 0x0024 0x000b 0x8001 0x0066 0x0023 0x0008 0x0000` | FDRI configuration-data write, 38838 16-bit words |
| 553 | 462732 | `0x002a 0x583d` | AUTO_CRC | CHECK | CRC | 2 | `0x002a583d` | 32-bit automatic CRC value following FDRI data |
| 554 | 462736 | `0x3022` | TYPE1 | WRITE | FAR_MAJ | 2 | `0x0316 0x0017` | FAR_MAJ=0x0316, FAR_MIN=0x0017 |
| 555 | 462742 | `0x30a1` | TYPE1 | WRITE | CMD | 1 | `0x0001` | CMD WCFG |
| 556 | 462746 | `0x5060 0x0000 0x0082` | TYPE2 | WRITE | FDRI | 130 | `sha256=4a51cd7b672ddf62592825f11db324b40624f210ae50e2ed6ae382a0f6c14515; first=0x757b 0x0000 0x0000 0x0000 0x0000 0x0000 0x0000 0x0000; last=0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff 0xffff` | FDRI configuration-data write, 130 16-bit words |
| 557 | 463012 | `0x0020 0x0748` | AUTO_CRC | CHECK | CRC | 2 | `0x00200748` | 32-bit automatic CRC value following FDRI data |
| 558 | 463016 | `0x30a1` | TYPE1 | WRITE | CMD | 1 | `0x000a` | CMD GRESTORE |
| 559 | 463020 | `0x30a1` | TYPE1 | WRITE | CMD | 1 | `0x0003` | CMD LFRM |
| 560 | 463024 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 561 | 463026 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 562 | 463028 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 563 | 463030 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 564 | 463032 | `0x30a1` | TYPE1 | WRITE | CMD | 1 | `0x000a` | CMD GRESTORE |
| 565 | 463036 | `0x30a1` | TYPE1 | WRITE | CMD | 1 | `0x0005` | CMD START |
| 566 | 463040 | `0x30e1` | TYPE1 | WRITE | MASK | 1 | `0x00ff` | WRITE 1 word(s) to MASK |
| 567 | 463044 | `0x30c1` | TYPE1 | WRITE | CTL | 1 | `0x0091` | WRITE 1 word(s) to CTL |
| 568 | 463048 | `0x3002` | TYPE1 | WRITE | CRC | 2 | `0x0016 0x73f8` | explicit 32-bit CRC check value 0x001673f8 |
| 569 | 463054 | `0x30a1` | TYPE1 | WRITE | CMD | 1 | `0x000d` | CMD DESYNC |
| 570 | 463058 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 571 | 463060 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 572 | 463062 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 573 | 463064 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 574 | 463066 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 575 | 463068 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 576 | 463070 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 577 | 463072 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 578 | 463074 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 579 | 463076 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 580 | 463078 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 581 | 463080 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 582 | 463082 | `0x2000` | TYPE1 | NOP | CRC | 0 | `` | No operation (UG380 Table 5-23) |
| 583 | 463084 | `20` | TRAILING_PARTIAL_WORD |  |  |  | `{"bytes": 1}` | single high byte of the UG380 NOP header 0x2000; no full word remains |
