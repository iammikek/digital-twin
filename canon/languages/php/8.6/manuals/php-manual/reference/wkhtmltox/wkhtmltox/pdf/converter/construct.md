<!-- Source: PHP Documentation, php/doc-en, reference/wkhtmltox/wkhtmltox/pdf/converter/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

wkhtmltox\PDF\Converter::\_\_construct

Create a new PDF converter

# Description

public

wkhtmltox\PDF\Converter::\_\_construct

array

settings

Creates a PDF converter, using optional configuration settings

# Parameters

`settings`  
<table>
<thead>
<tr>
<th>Name</th>
<th>Description</th>
<th>Values</th>
<th>Changelog</th>
</tr>
</thead>
<tbody>
<tr>
<td>size.pageSize</td>
<td>paper size of output document</td>
<td>A4</td>
<td>&gt;= 0.1.0</td>
</tr>
<tr>
<td>size.width</td>
<td>with of the output document</td>
<td>210mm</td>
<td>&gt;= 0.1.0</td>
</tr>
<tr>
<td>size.height</td>
<td>height of the output document</td>
<td>297mm</td>
<td>&gt;= 0.1.0</td>
</tr>
<tr>
<td>orientation</td>
<td>orientation of the output document</td>
<td><table>
<tbody>
<tr>
<td>Landscape</td>
</tr>
<tr>
<td>Portrait</td>
</tr>
</tbody>
</table></td>
<td>&gt;= 0.1.0</td>
</tr>
<tr>
<td>colorMode</td>
<td>color mode of the output document</td>
<td><table>
<tbody>
<tr>
<td>Color</td>
</tr>
<tr>
<td>Greyscale</td>
</tr>
</tbody>
</table></td>
<td>&gt;= 0.1.0</td>
</tr>
<tr>
<td>resolution</td>
<td>resolution of the output document</td>
<td>most likely has no effect</td>
<td>&gt;= 0.1.0</td>
</tr>
<tr>
<td>dpi</td>
<td>dpi to use while printing</td>
<td>80</td>
<td>&gt;= 0.1.0</td>
</tr>
<tr>
<td>pageOffset</td>
<td>integer added to page numbers generating headers, footers, and toc</td>
<td></td>
<td>&gt;= 0.1.0</td>
</tr>
<tr>
<td>copies</td>
<td></td>
<td></td>
<td>&gt;= 0.1.0</td>
</tr>
<tr>
<td>collate</td>
<td>collate copies</td>
<td>boolean</td>
<td>&gt;= 0.1.0</td>
</tr>
<tr>
<td>outline</td>
<td>generate PDF outline</td>
<td>boolean</td>
<td>&gt;= 0.1.0</td>
</tr>
<tr>
<td>outlineDepth</td>
<td>maximum depth of outline</td>
<td></td>
<td>&gt;= 0.1.0</td>
</tr>
<tr>
<td>dumpOutline</td>
<td>path of file to dump outline XML</td>
<td></td>
<td>&gt;= 0.1.0</td>
</tr>
<tr>
<td>out</td>
<td>path of output file, if "-" stdout is used</td>
<td></td>
<td>&gt;= 0.1.0</td>
</tr>
<tr>
<td>documentTitle</td>
<td>title for the output document</td>
<td></td>
<td>&gt;= 0.1.0</td>
</tr>
<tr>
<td>useCompression</td>
<td>enable or disable lossless compression</td>
<td>boolean</td>
<td>&gt;= 0.1.0</td>
</tr>
<tr>
<td>margin.top</td>
<td>size of the top margin</td>
<td>2cm</td>
<td>&gt;= 0.1.0</td>
</tr>
<tr>
<td>margin.bottom</td>
<td>size of the bottom margin</td>
<td>2cm</td>
<td>&gt;= 0.1.0</td>
</tr>
<tr>
<td>margin.left</td>
<td>size of the left margin</td>
<td>2cm</td>
<td>&gt;= 0.1.0</td>
</tr>
<tr>
<td>margin.right</td>
<td>size of the right margin</td>
<td>2cm</td>
<td>&gt;= 0.1.0</td>
</tr>
<tr>
<td>imageDPI</td>
<td>maximum DPI for images in the output document</td>
<td></td>
<td>&gt;= 0.1.0</td>
</tr>
<tr>
<td>imageQuality</td>
<td>the jpeg compression factor for images in the output document</td>
<td>94</td>
<td>&gt;= 0.1.0</td>
</tr>
<tr>
<td>load.cookieJar</td>
<td>path of file used to load and store cookies</td>
<td>/tmp/cookies.txt</td>
<td>&gt;= 0.1.0</td>
</tr>
</tbody>
</table>
