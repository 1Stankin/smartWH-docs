# Product scanning and voice stock queries

## Match the product for a pick

1. Open a new pick task. Tap **Сканировать код** (Scan code), grant camera access and aim at the product’s EAN-13 barcode or product QR code. A QR code on the shelf identifies the bin.
2. The phone sends the scanned code for validation. For manual entry, fill in **Штрихкод товара** (Product barcode) and tap **Проверить код** (Check code). If the label is hard to read, ask the operator to check the barcode in the product catalogue.
3. Check the product name and SKU at the top of the task and the barcode under **Товар проверен** (Product verified). To check another label, tap **Сканировать снова** (Scan again) or the pencil beside the verified code. An unknown code or another product’s code produces an error. Retry with the correct label. Stock changes after you confirm the bin and quantity in the [task](operations.md).

```{screenshot} ../../assets/screenshots/android/product-check.png
:alt: Pick task after the product barcode has been verified
:width: 320px

Product verified in a pick task
```

Keep one label inside the scanner frame. If the camera is unavailable, tap **Ввести код вручную** (Enter code manually). The product code is optional for putaway and transfers. If you enter a code, validate it. After an error, those two modes offer **Продолжить без проверки товара** (Continue without checking the item). A pick always requires a matching code.

## Check the bin address

Tap the scanner icon next to the address and aim at a bin QR code, such as `A-1-1`. Check this address separately from the product label. The pick bin is prefilled. Tap the pencil to edit it. Scanning the bin is optional for putaway and transfers. If supplied, the address must match a bin on the task. Either end of a transfer route is accepted.

## Look up a bin by voice

On the task screen, tap **Остатки голосом → Назвать адрес** (Stock by voice → Say bin address), grant microphone access and say «Остатки в ячейке А-1-1» (Stock in bin A-1-1). Check the recognized address next to the result. The phone retrieves products and quantities from the server and reads them aloud when a Russian voice is available. The system speech recognition service may require internet access.

If the address was misheard or voice input is unavailable, enter `A-1-1` under **Ввести адрес вручную** (Enter address manually) and tap the arrow on the right.

```{screenshot} ../../assets/screenshots/android/stock-by-bin.png
:alt: Stock lookup screen showing the item and quantity in the selected bin
:width: 320px

Stock by bin address
```

For spoken output, install a Russian voice that works offline in Android's text-to-speech settings. If no suitable voice is available, the app still displays the products and quantities. If the recognizer reports a microphone access error, check the Android permissions for both SmartWH and the recognition service.

## Labels for the sample warehouse

The bundled data comes with {download}`EAN-13 product labels (PDF) <../../assets/downloads/labels/product_EAN13_labels.pdf>` and {download}`bin QR labels (PDF) <../../assets/downloads/labels/location_QR_labels.pdf>`. Some printed digits differ from the encoded bars. Use the catalogue value for manual entry. For your own warehouse, use labels matching your data.
