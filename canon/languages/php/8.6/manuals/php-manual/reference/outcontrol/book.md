<!-- Source: PHP Documentation, php/doc-en, reference/outcontrol/book.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

The Output Control functions allow you to control when output is sent from the script. This can be useful in several different situations, especially if you need to send headers to the browser after your script has begun outputting data. The Output Control functions do not affect headers sent using `header` or `setcookie`, only functions such as `echo` and data between blocks of PHP code.
