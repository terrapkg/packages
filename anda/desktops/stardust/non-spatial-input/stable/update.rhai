let tags = gh_tags("StardustXR/non-spatial-input");
tags.reverse();
for tag in tags {
    if !tag.contains("-") {
        rpm.version(tag);
        break;
    }
}
