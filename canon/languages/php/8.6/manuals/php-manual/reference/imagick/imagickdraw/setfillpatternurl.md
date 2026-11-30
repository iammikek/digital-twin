<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagickdraw/setfillpatternurl.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ImagickDraw::setFillPatternURL

Sets the URL to use as a fill pattern for filling objects

# Description

    bool ImagickDraw::setFillPatternURL(string $fill_url)

Sets the URL to use as a fill pattern for filling objects. Only local URLs ("#identifier") are supported at this time. These local URLs are normally created by defining a named fill pattern with DrawPushPattern/DrawPopPattern.

# Parameters

`fill_url`  
URL to use to obtain fill pattern.

# Return Values
