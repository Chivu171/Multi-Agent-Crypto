# Citation check: 50 sampled mismatches

Labels by an AI assistant (Claude). **Author: read each case and change `label` if you disagree.**

Labels: `unrelated_line` = cited line does not concern the claim; `partial_support` = supports another part or the same story, not the number; `measurement_error` = matcher wrong.


## 1. 2023-08-02 · Market_Agent · **partial_support**
- Claim: Các tín hiệu kỹ thuật bao gồm short_long_ma và MACD đều đang ở trạng thái BUY, trong khi RSI14 ở mức 47.01 và Bollinger Bands ở trạng thái hold.
- Numbers: 47.01
- Cited: `short_long_ma_signal: buy`
- Cited: `macd_signal: buy`
- Cited: `bollinger_bands_signal: hold`

## 2. 2023-08-24 · Sentiment_Agent · **unrelated_line**
- Claim: Bitcoin tăng 3,6% lên 26.794 USD vào thứ Tư nhờ kỳ vọng ngân hàng trung ương tạm dừng tăng lãi suất.
- Numbers: 3,6, 26.794
- Cited: `This month’s crypto retreat may get worse if key charts for Ether , the second-largest token, prove prophetic.`

## 3. 2023-03-15 · Financial_Agent · **unrelated_line**
- Claim: Vào ngày 14/03/2023, tổng giá trị chuyển tiền của BTC giảm 42.05% và tổng quy mô sử dụng giảm 19.19% so với ngày trước đó.
- Numbers: 42.05, 19.19
- Cited: `total_transactions: 5970904 (-6.66% vs 2023-03-13)`
- Cited: `average_fee: 0.005120881160870915 (+279.16% vs 2023-03-13)`

## 4. 2023-05-12 · Financial_Agent · **unrelated_line**
- Claim: Số lượng địa chỉ duy nhất giảm 10.07% trong khi tổng kích thước khối lượng sử dụng tăng 25.76% so với ngày trước đó.
- Numbers: 10.07, 25.76
- Cited: `BTC on-chain transaction statistics for 2023-05-11 (full UTC day before the decision).`
- Cited: `average_fee: 0.00982307644658583 (-31.09% vs 2023-05-10)`

## 5. 2023-11-12 · RCA · **partial_support**
- Claim: Chỉ báo MACD và tín hiệu MA ngắn/dài đang ở trạng thái SELL, trong khi RSI14 ở mức 80.69.
- Numbers: 80.69
- Cited: `short_long_ma_signal: sell`
- Cited: `macd_signal: sell`
- Cited: `bollinger_bands_signal: hold`

## 6. 2023-08-19 · Sentiment_Agent · **partial_support**
- Claim: Bitcoin đã giảm giá khoảng 6% xuống mức 26.038,41 USD vào ngày 18/08/2023.
- Numbers: 26.038,41
- Cited: `The price of bitcoin (BTC-USD) tumbled as much as 9% Thursday and briefly dropped below $26,000, the biggest one-day change in the world’s largest digital currency this year.`

## 7. 2023-06-06 · Sentiment_Agent · **partial_support**
- Claim: SEC kiện Binance vi phạm luật chứng khoán, khiến giá Bitcoin giảm 5,5% xuống 25.662,50 USD.
- Numbers: 5,5, 25.662,50
- Cited: `Securities and Exchange Commission charged Binance, the largest crypto exchange in the world, with violating securities laws.`

## 8. 2023-11-04 · Financial_Agent · **unrelated_line**
- Claim: Chỉ số RSI14 của giá mở cửa BTC đạt 82.73, mức được coi là quá mua (overbought) đối với các nhà giao dịch kỹ thuật.
- Numbers: 82.73
- Cited: `EMA50 of daily opens: 29739.82`

## 9. 2023-07-18 · Market_Agent · **unrelated_line**
- Claim: RSI14 của giá mở cửa hàng ngày là 39.82 và tín hiệu MA ngắn hạn là SELL.
- Numbers: 39.82
- Cited: `EMA50 of daily opens: 28785.57`

## 10. 2023-04-15 · Financial_Agent · **unrelated_line**
- Claim: Vào ngày 2023-04-14, tổng giá trị chuyển khoản giảm 30.55% và quy mô tổng thể giảm 18.01% so với ngày trước đó.
- Numbers: 30.55, 18.01
- Cited: `total_transactions: 8531864 (-6.65% vs 2023-04-13)`

## 11. 2023-12-08 · Market_Agent · **unrelated_line**
- Claim: Chỉ báo RSI14 của giá mở cửa hàng ngày ở mức 83.48, trong khi tín hiệu MACD và short/long MA đều ở trạng thái SELL.
- Numbers: 83.48
- Cited: `EMA50 of daily opens: 36018.82`

## 12. 2023-05-25 · Financial_Agent · **unrelated_line**
- Claim: Vào ngày 24/05/2023, số lượng giao dịch BTC tăng 47.93% và tổng giá trị chuyển tiền tăng 31.25% so với ngày trước đó.
- Numbers: 47.93, 31.25
- Cited: `unique_addresses: 1166183 (-0.85% vs 2023-05-23)`

## 13. 2023-12-09 · RCA · **partial_support**
- Claim: Chỉ số RSI14 đạt mức 84.29 và các tín hiệu MACD cùng short_long_ma đều là SELL.
- Numbers: 84.29
- Cited: `EMA50 of daily opens: 36367.64`
- Cited: `short_long_ma_signal: sell`
- Cited: `macd_signal: sell`

## 14. 2023-09-07 · Sentiment_Agent · **partial_support**
- Claim: Thị trường đang đối mặt với áp lực giảm giá khi BTC giữ dưới mức 26.000 USD và các tín hiệu kỹ thuật như MACD và MA ngắn/dài đều ở trạng thái bán.
- Numbers: 26.000
- Cited: `RSI14 of daily opens: 42.33`
- Cited: `short_long_ma_signal: sell`

## 15. 2023-05-07 · RCA · **unrelated_line**
- Claim: Dữ liệu on-chain ngày 2023-05-06 cho thấy tổng giá trị chuyển khoản giảm 57.03% so với ngày trước đó.
- Numbers: 57.03
- Cited: `total_transactions: 4775869 (-4.88% vs 2023-05-05)`

## 16. 2023-12-12 · Market_Agent · **unrelated_line** (cites the previous day's open)
- Claim: Giá mở cửa ngày 2023-12-12 là 41238.73, cao hơn mức EMA20 là 40661.33.
- Numbers: 41238.73, 40661.33
- Cited: `Open 2023-12-11: 43792.02`

## 17. 2023-06-22 · RCA · **partial_support**
- Claim: Bitcoin đã vượt ngưỡng 30.000 USD nhờ sự quan tâm từ các tổ chức tài chính lớn như BlackRock, WisdomTree và Invesco thông qua các hồ sơ đăng ký ETF.
- Numbers: 30.000
- Cited: `Article 1 | Wed, 21 Jun 2023 07:00:00 GMT | Bitcoin Hits a Six-Week High as Financial Titans Step Up Crypto Initiatives - Bloomberg`
- Cited: `On Tuesday, Invesco Ltd.`
- Cited: `Article 3 | Wed, 21 Jun 2023 07:00:00 GMT | Bitcoin rallies to touch highest level since April as traders get bullish on ETF news - CNBC`

## 18. 2023-09-12 · Sentiment_Agent · **unrelated_line**
- Claim: Thị trường chịu áp lực giảm do lo ngại FTX có thể bắt đầu thanh lý 3,4 tỷ USD tài sản kỹ thuật số vào ngày 13 tháng 9.
- Numbers: 3,4
- Cited: `futures gained ahead of crucial inflation data release while European bourses gained ahead of the central bank policy meeting later this week.`

## 19. 2023-04-06 · Market_Agent · **unrelated_line**
- Claim: Chỉ số RSI14 của giá mở cửa hàng ngày ở mức 56.97.
- Numbers: 56.97
- Cited: `EMA50 of daily opens: 25300.79`

## 20. 2023-07-01 · RCA · **unrelated_line**
- Claim: Vào ngày 30-06-2023, tổng giá trị chuyển khoản trên mạng lưới BTC tăng 121.20% so với ngày 29-06-2023.
- Numbers: 121.20
- Cited: `total_transactions: 8601556 (+15.50% vs 2023-06-29)`

## 21. 2023-11-02 · Sentiment_Agent · **partial_support**
- Claim: MicroStrategy reported a third-quarter net loss of $143.4 million due to a writedown from declining cryptocurrency value.
- Numbers: 143.4
- Cited: `Revenue from the software business rose about 3% to $129.5 million, above the average forecast of $125.8 million of analysts surveyed by Bloomberg.`

## 22. 2023-09-20 · Market_Agent · **unrelated_line**
- Claim: Chỉ số RSI14 của giá mở cửa hàng ngày đang ở mức 68.70.
- Numbers: 68.70
- Cited: `EMA50 of daily opens: 27339.71`

## 23. 2023-07-17 · RCA · **unrelated_line**
- Claim: Vào ngày 2023-07-16, số lượng giao dịch BTC giảm 15.90%, tổng giá trị chuyển khoản giảm 4.07% và tổng quy mô sử dụng giảm 23.27% so với ngày trước đó.
- Numbers: 15.90, 4.07, 23.27
- Cited: `unique_addresses: 1379338 (+1.89% vs 2023-07-15)`

## 24. 2023-10-18 · Market_Agent · **unrelated_line**
- Claim: Chỉ số RSI14 của giá mở cửa hàng ngày đạt mức 61.11.
- Numbers: 61.11
- Cited: `EMA20 of daily opens: 27372.17`

## 25. 2023-06-23 · Sentiment_Agent · **unrelated_line**
- Claim: Giá Bitcoin đã dao động quanh mức 30.000 USD khi các nhà đầu tư đánh giá các đơn đăng ký ETF tại Mỹ.
- Numbers: 30.000
- Cited: `He is a member of CNBC's Financial Advisor Council.`

## 26. 2024-01-29 · Sentiment_Agent · **unrelated_line**
- Claim: ARK Invest đã bán 2,226,191 cổ phiếu BITO và mua 1,563,619 cổ phiếu ARKB từ ngày 19 tháng 1.
- Numbers: 2,226,191, 1,563,619
- Cited: `The FCA’s ban appeared to be largely motivated by the emergence of leveraged products such as contracts for difference, with some operators offering as much as 100 times leverage on bitcoin, itself a highly volatile token.`

## 27. 2023-10-22 · Sentiment_Agent · **unrelated_line** (same article, different sentence)
- Claim: Robert Kiyosaki dự báo Bitcoin có thể đạt mức 135.000 USD.
- Numbers: 135.000
- Cited: `Silver from $23 to $68 an ounce.`

## 28. 2023-05-12 · Market_Agent · **unrelated_line**
- Claim: Chỉ số RSI14 của giá mở cửa hàng ngày đang ở mức 28.34.
- Numbers: 28.34
- Cited: `EMA20 of daily opens: 28354.35`

## 29. 2023-03-25 · RCA · **unrelated_line** (cites the previous day's open)
- Claim: Giá mở cửa của BTC vào ngày 25/03/2023 là 27487.34, thấp hơn so với ngày trước đó.
- Numbers: 27487.34
- Cited: `Open 2023-03-24: 28324.11`

## 30. 2023-02-28 · Sentiment_Agent · **unrelated_line**
- Claim: Sự xuất hiện của Ordinals đã tạo ra sự quan tâm đáng kể với hơn 90.000 bản khắc (inscriptions) được đúc trong khoảng một tháng.
- Numbers: 90.000
- Cited: `economy.`

## 31. 2023-09-07 · Financial_Agent · **unrelated_line**
- Claim: Tổng giá trị chuyển tiền giảm 27.61% và tổng quy mô sử dụng giảm 20.88% so với ngày trước đó.
- Numbers: 27.61, 20.88
- Cited: `total_transactions: 4415833 (-5.07% vs 2023-09-05)`
- Cited: `average_fee: 0.0020207478630668426 (+4.32% vs 2023-09-05)`

## 32. 2023-08-16 · Financial_Agent · **unrelated_line**
- Claim: Tổng giá trị chuyển khoản giảm 6.19% so với ngày 14/08/2023.
- Numbers: 6.19
- Cited: `total_transactions: 8055632 (+8.27% vs 2023-08-14)`

## 33. 2023-02-21 · Financial_Agent · **partial_support**
- Claim: Số lượng ví nắm giữ trên 1 BTC đã tăng từ khoảng 814.000 năm ngoái lên mức 982.000 hiện tại.
- Numbers: 814.000, 982.000
- Cited: `However, the number of smaller investors in BTC, wallets holding over one coin, has gradually increased over the past five years with some dips, despite the dramatic changes in the price of the digital currency we’ve seen in the time period.`

## 34. 2023-11-22 · Market_Agent · **partial_support**
- Claim: Chỉ báo short/long MA phát tín hiệu bán, trong khi MACD báo mua và RSI14 ở mức 51.56.
- Numbers: 51.56
- Cited: `short_long_ma_signal: sell`
- Cited: `macd_signal: buy`
- Cited: `bollinger_bands_signal: hold`

## 35. 2023-07-01 · Market_Agent · **partial_support**
- Claim: Chỉ số RSI14 đạt 80.55, trong khi các tín hiệu MACD và short_long_ma_signal đều là SELL.
- Numbers: 80.55
- Cited: `EMA50 of daily opens: 28158.74`
- Cited: `short_long_ma_signal: sell`
- Cited: `macd_signal: sell`

## 36. 2023-05-01 · Sentiment_Agent · **unrelated_line**
- Claim: Giá cổ phiếu của First Republic Bank đã giảm 43,20% vào thứ Sáu sau khi ngân hàng này báo cáo lượng tiền gửi giảm 40,8%.
- Numbers: 43,20, 40,8
- Cited: `The three indexes closed higher last Friday on strong earnings from Intel Corp.`

## 37. 2023-06-28 · Financial_Agent · **unrelated_line**
- Claim: Tổng quy mô sử dụng (total size used) của mạng lưới BTC giảm 29.61% so với ngày 2023-06-26.
- Numbers: 29.61
- Cited: `average_fee: 0.002890936720295937 (-12.64% vs 2023-06-26)`

## 38. 2023-03-27 · RCA · **partial_support**
- Claim: Chỉ báo RSI14 của giá mở cửa BTC đạt mức 75.33, trong khi các tín hiệu MACD và MA ngắn/dài hạn đều ở trạng thái SELL.
- Numbers: 75.33
- Cited: `EMA50 of daily opens: 24604.49`
- Cited: `short_long_ma_signal: sell`
- Cited: `macd_signal: sell`

## 39. 2024-01-22 · RCA · **partial_support**
- Claim: Tổng tài sản quản lý (AUM) của các quỹ Spot Bitcoin ETF đạt gần 4 tỷ USD sau 6 ngày ra mắt, với dòng tiền ròng tổng thể là dương 1,2 tỷ USD.
- Numbers: 1,2
- Cited: `Meanwhile, the rest of the spot Bitcoin ETFs experienced a 34% increase in daily trading volume by the fifth day of trading.`
- Cited: `Let us know what you loved about this article, what could be improved, or share any other feedback by filling out this short form.`

## 40. 2023-04-16 · Financial_Agent · **unrelated_line**
- Claim: Tổng giá trị chuyển tiền tăng 36.87% và tổng kích thước sử dụng tăng 30.61% so với ngày 14/04/2023.
- Numbers: 36.87, 30.61
- Cited: `total_transactions: 8703715 (+2.01% vs 2023-04-14)`
- Cited: `average_fee: 0.0011016236438681068 (-32.02% vs 2023-04-14)`

## 41. 2023-04-28 · Sentiment_Agent · **partial_support**
- Claim: Hệ số tương quan âm 90 ngày giữa Bitcoin và chỉ số USD (DXY) đã giảm xuống mức thấp hai tháng là -0,70.
- Numbers: 0,70
- Cited: `Dollar Index (DXY), which gauges the greenback's exchange rate against major fiat currencies, including the euro.`

## 42. 2023-12-09 · Market_Agent · **unrelated_line**
- Claim: Chỉ số RSI14 đạt 84.29, trong khi tín hiệu MACD và short_long_ma đều là SELL.
- Numbers: 84.29
- Cited: `EMA50 of daily opens: 36367.64`

## 43. 2023-10-23 · Financial_Agent · **unrelated_line**
- Claim: Tổng quy mô sử dụng (total size used) tăng 23.93% vào ngày 2023-10-22 so với ngày 2023-10-21.
- Numbers: 23.93
- Cited: `average_fee: 0.0009358577078849046 (+0.10% vs 2023-10-21)`

## 44. 2023-09-01 · Market_Agent · **unrelated_line** (claim written in Portuguese)
- Claim: O indicador RSI14 registrou 43.25 e o MACD apresenta sinal de venda (sell).
- Numbers: 43.25
- Cited: `EMA50 of daily opens: 28417.39`

## 45. 2023-04-09 · Sentiment_Agent · **unrelated_line**
- Claim: Độ khó khai thác Bitcoin đạt mức cao kỷ lục lần thứ 4 trong năm 2023 vào ngày 06/04, đạt 47.8 trillion.
- Numbers: 47.8
- Cited: `The company, founded in 2015, had grown to employ more than 200 people in four offices around the world, with $5 billion traded on Paxful by more than 12 million users over the course of its existence, according to court filings.`

## 46. 2023-06-27 · Financial_Agent · **unrelated_line**
- Claim: Phí trung bình tăng 25.81% và số lượng giao dịch coinbase tăng 5.52% so với ngày 2023-06-25.
- Numbers: 25.81, 5.52
- Cited: `total_value_transferred: 179496668.0784384 (+36.01% vs 2023-06-25)`
- Cited: `total_size_used: 303869354666 (+1.17% vs 2023-06-25)`

## 47. 2023-11-13 · RCA · **unrelated_line**
- Claim: Chỉ số RSI14 của giá mở cửa Bitcoin đạt mức 77.70.
- Numbers: 77.70
- Cited: `EMA50 of daily opens: 31262.18`

## 48. 2023-09-26 · RCA · **measurement_error** (matcher bug: '26,253.78' was misread; EMA20 is cited correctly (fixed in the script))
- Claim: Giá mở cửa của BTC ngày 25/09/2023 là 26,253.78 USD, thấp hơn mức EMA20 (26,472.35) và EMA50 (27,144.61).
- Numbers: 26,253.78, 26,472.35, 27,144.61
- Cited: `Open 2023-09-24: 26579.37`
- Cited: `Open 2023-09-26: 26294.76`
- Cited: `EMA20 of daily opens: 26472.35`

## 49. 2023-06-01 · Sentiment_Agent · **unrelated_line**
- Claim: Thị trường chứng khoán châu Á suy yếu với Hang Seng giảm 1,94% và Nikkei 225 giảm 1,41%.
- Numbers: 1,94, 1,41
- Cited: `Fibonacci retracement levels indicate that $0.087 to $0.091 could act as resistance during a pullback.`

## 50. 2023-05-29 · Sentiment_Agent · **unrelated_line**
- Claim: Giá Bitcoin tăng 3,98% trong 24 giờ lên mức 28.195 USD sau thỏa thuận nâng trần nợ công của Hoa Kỳ.
- Numbers: 3,98, 28.195
- Cited: `Ultimately, all the big questions are not, "What does the machine do?" Ultimately, all the big questions are, "What do we do?" LLMs are basically very fancy autocompletes.`
