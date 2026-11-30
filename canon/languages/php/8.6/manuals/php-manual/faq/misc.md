<!-- Source: PHP Documentation, php/doc-en, faq/misc.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Miscellaneous Questions

There can be some questions we can't put into other categories. Here you can find them.

**Q:** How can I handle the bz2-compressed manuals on Windows?

**A:** If you don't have an archiver-tool to handle bz2 files [download](https://www.sourceware.org/bzip2/) the command line tool from Redhat (please find further information below).

If you would not like to use a command line tool, you can try free tools like [Stuffit Expander](https://www.stuffit.com/), [UltimateZip](https://www.ultimatezip.com/), [7-Zip](https://www.7-zip.org/), or [Quick Zip](https://www.quickzip.org/). If you have tools like [WinRAR](https://www.rarlab.com/) or [Power Archiver](https://www.powerarchiver.com/), you can easily decompress the bz2 files with them. If you use Total Commander (formerly Windows Commander), a bz2 plugin for that program is freely available from the [Total Commander](https://www.ghisler.com/) site.

The bzip2 command line tool from Redhat:

Win2k Sp2 users grab the latest version 1.0.2, all other Windows users should grab version 1.00. After downloading, rename the executable to bzip2.exe. For convenience, put it into a directory in your path, e.g. C:\Windows where C represents your Windows installation drive.

Note: lang stands for your language and x for the desired format, e.g.: pdf. To decompress the php_manual_lang.x.bz2 file, follow these simple instructions:

- open a command prompt window

- cd to the folder where you stored the downloaded php_manual_lang.x.bz2

- invoke bzip2 -d php_manual_lang.x.bz2, extracting php_manual_lang.x in the same folder

In case you downloaded the php_manual_lang.tar.bz2 with many HTML files in it, the procedure is the same. The only difference is that you get a file php_manual_lang.tar. The tar format is known to be treated with most common archivers on Windows like e.g. [WinZip](https://www.winzip.com/).
