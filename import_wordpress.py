#!/usr/bin/env python3

import html
import os
import re
import shutil
import urllib.parse
import xml.etree.ElementTree as element_tree


workspace_directory = os.path.dirname(os.path.abspath(__file__))
xml_export_path = os.path.join(workspace_directory, "WordPress.2026-05-12.xml")
mirrored_site_path = os.path.join(workspace_directory, "equalitytime.co.uk")
jekyll_site_path = workspace_directory
jekyll_posts_path = os.path.join(jekyll_site_path, "_posts")
jekyll_pages_path = os.path.join(jekyll_site_path, "imported-pages")
jekyll_uploads_path = os.path.join(jekyll_site_path, "wp-content", "uploads")

namespace_map = {
    "excerpt": "http://wordpress.org/export/1.2/excerpt/",
    "content": "http://purl.org/rss/1.0/modules/content/",
    "wfw": "http://wellformedweb.org/CommentAPI/",
    "dc": "http://purl.org/dc/elements/1.1/",
    "wp": "http://wordpress.org/export/1.2/",
}

known_site_hosts = {
    "equalitytime.co.uk",
    "www.equalitytime.co.uk",
    "3.9.16.32",
    "kbiyx86als2gtl9f1owsrxmd-wpengine.netdna-ssl.com",
    "joereddington.com",
    "www.joereddington.com",
}


def element_text(parent_element, path):
    found_element = parent_element.find(path, namespace_map)
    if found_element is None or found_element.text is None:
        return ""
    return found_element.text


def clean_slug(slug_value, fallback_value):
    source_value = slug_value or fallback_value or "item"
    cleaned_value = source_value.strip().lower()
    cleaned_value = re.sub(r"[^a-z0-9]+", "-", cleaned_value)
    cleaned_value = cleaned_value.strip("-")
    return cleaned_value or "item"


def yaml_quote(text_value):
    return '"' + text_value.replace("\\", "\\\\").replace('"', '\\"') + '"'


def strip_block_editor_comments(html_text):
    return re.sub(r"<!--\s*/?wp:[^>]*-->", "", html_text)


def normalise_url_variants(url_value):
    if not url_value:
        return set()

    parsed_url = urllib.parse.urlparse(url_value)
    if not parsed_url.scheme or not parsed_url.netloc:
        return set()

    clean_path = parsed_url.path or "/"
    variants = {
        f"http://{parsed_url.netloc}{clean_path}",
        f"https://{parsed_url.netloc}{clean_path}",
    }

    if clean_path.endswith("/"):
        variants.add(f"http://{parsed_url.netloc}{clean_path[:-1]}")
        variants.add(f"https://{parsed_url.netloc}{clean_path[:-1]}")
    else:
        variants.add(f"http://{parsed_url.netloc}{clean_path}/")
        variants.add(f"https://{parsed_url.netloc}{clean_path}/")

    return {variant for variant in variants if variant}


def build_internal_link_map(channel_element):
    internal_link_map = {}

    for item_element in channel_element.findall("item"):
        post_type = element_text(item_element, "wp:post_type")
        post_status = element_text(item_element, "wp:status")
        if post_type not in {"post", "page"} or post_status != "publish":
            continue

        post_id = element_text(item_element, "wp:post_id")
        post_date = element_text(item_element, "wp:post_date")
        post_slug = clean_slug(
            element_text(item_element, "wp:post_name"),
            element_text(item_element, "title"),
        )
        source_link = element_text(item_element, "link").strip()

        if post_type == "post":
            local_permalink = "/" + post_date[:10].replace("-", "/") + "/" + post_slug + "/"
        else:
            parsed_link = urllib.parse.urlparse(source_link)
            local_permalink = parsed_link.path or "/" + post_slug + "/"
            if not local_permalink.endswith("/"):
                local_permalink += "/"

        for url_variant in normalise_url_variants(source_link):
            internal_link_map[url_variant] = local_permalink

        if post_id:
            for host_name in ("equalitytime.co.uk", "www.equalitytime.co.uk"):
                internal_link_map[f"https://{host_name}/?p={post_id}"] = local_permalink
                internal_link_map[f"http://{host_name}/?p={post_id}"] = local_permalink
                internal_link_map[f"https://{host_name}/index.html?p={post_id}"] = local_permalink
                internal_link_map[f"http://{host_name}/index.html?p={post_id}"] = local_permalink

    return internal_link_map


def rewrite_urls(html_text, internal_link_map):
    def replace_url(match_object):
        matched_url = html.unescape(match_object.group(0))
        cleaned_url = matched_url.rstrip('.,)')
        trailing_text = matched_url[len(cleaned_url):]
        parsed_url = urllib.parse.urlparse(cleaned_url)

        if parsed_url.netloc in known_site_hosts:
            if cleaned_url in internal_link_map:
                return internal_link_map[cleaned_url] + trailing_text

            mirror_relative_path = parsed_url.path.lstrip("/")
            mirror_full_path = os.path.join(mirrored_site_path, mirror_relative_path)

            if mirror_relative_path and os.path.exists(mirror_full_path):
                return "/" + mirror_relative_path + trailing_text

            if mirror_relative_path.startswith("wp-content/"):
                uploads_full_path = os.path.join(mirrored_site_path, mirror_relative_path)
                if os.path.exists(uploads_full_path):
                    return "/" + mirror_relative_path + trailing_text

        return matched_url

    url_pattern = r"https?://[^\s\"'<>]+"
    rewritten_text = re.sub(url_pattern, replace_url, html_text)

    for source_url, target_url in internal_link_map.items():
        rewritten_text = rewritten_text.replace(source_url, target_url)

    return rewritten_text


def front_matter_lines(title_value, layout_value, permalink_value, date_value, category_values, tag_values):
    lines = ["---", f"layout: {layout_value}"]

    if title_value:
        lines.append(f"title: {yaml_quote(title_value)}")

    if permalink_value:
        lines.append(f"permalink: {yaml_quote(permalink_value)}")

    if date_value:
        lines.append(f"date: {yaml_quote(date_value)}")

    if category_values:
        lines.append("categories:")
        for category_value in category_values:
            lines.append(f"  - {yaml_quote(category_value)}")

    if tag_values:
        lines.append("tags:")
        for tag_value in tag_values:
            lines.append(f"  - {yaml_quote(tag_value)}")

    lines.append("---")
    return "\n".join(lines)


def item_terms(item_element):
    category_values = []
    tag_values = []

    for term_element in item_element.findall("category"):
        domain_value = term_element.attrib.get("domain", "")
        slug_value = term_element.attrib.get("nicename", "")
        if not slug_value:
            slug_value = (term_element.text or "").strip()
        if not slug_value:
            continue
        if domain_value == "category":
            category_values.append(slug_value)
        if domain_value == "post_tag":
            tag_values.append(slug_value)

    return sorted(set(category_values)), sorted(set(tag_values))


def write_post(item_element, internal_link_map):
    title_value = element_text(item_element, "title").strip()
    date_value = element_text(item_element, "wp:post_date").strip()
    post_slug = clean_slug(element_text(item_element, "wp:post_name"), title_value)
    file_name = f"{date_value[:10]}-{post_slug}.md"
    file_path = os.path.join(jekyll_posts_path, file_name)
    category_values, tag_values = item_terms(item_element)
    content_value = element_text(item_element, "content:encoded")
    content_value = strip_block_editor_comments(content_value).strip()
    content_value = rewrite_urls(content_value, internal_link_map)
    permalink_value = "/" + date_value[:10].replace("-", "/") + "/" + post_slug + "/"

    with open(file_path, "w", encoding="utf-8") as output_file:
        output_file.write(
            front_matter_lines(
                title_value=title_value,
                layout_value="post",
                permalink_value=permalink_value,
                date_value=date_value,
                category_values=category_values,
                tag_values=tag_values,
            )
        )
        output_file.write("\n\n")
        output_file.write(content_value)
        output_file.write("\n")


def write_page(item_element, internal_link_map):
    title_value = element_text(item_element, "title").strip()
    source_link = element_text(item_element, "link").strip()
    link_path = urllib.parse.urlparse(source_link).path or "/"
    if not link_path.endswith("/"):
        link_path += "/"

    file_slug = clean_slug(element_text(item_element, "wp:post_name"), title_value or "page")
    file_name = "home.md" if link_path == "/" else f"{file_slug}.md"
    file_path = os.path.join(jekyll_pages_path, file_name)
    category_values, tag_values = item_terms(item_element)
    content_value = element_text(item_element, "content:encoded")
    content_value = strip_block_editor_comments(content_value).strip()
    content_value = rewrite_urls(content_value, internal_link_map)
    date_value = element_text(item_element, "wp:post_date").strip()

    with open(file_path, "w", encoding="utf-8") as output_file:
        output_file.write(
            front_matter_lines(
                title_value=title_value,
                layout_value="page",
                permalink_value=link_path,
                date_value=date_value,
                category_values=category_values,
                tag_values=tag_values,
            )
        )
        output_file.write("\n\n")
        output_file.write(content_value)
        output_file.write("\n")


def copy_uploads_directory():
    source_uploads_path = os.path.join(mirrored_site_path, "wp-content", "uploads")
    if not os.path.isdir(source_uploads_path):
        return False

    os.makedirs(os.path.dirname(jekyll_uploads_path), exist_ok=True)
    shutil.copytree(source_uploads_path, jekyll_uploads_path, dirs_exist_ok=True)
    return True


def main():
    os.makedirs(jekyll_posts_path, exist_ok=True)
    os.makedirs(jekyll_pages_path, exist_ok=True)

    xml_tree = element_tree.parse(xml_export_path)
    channel_element = xml_tree.getroot().find("channel")
    if channel_element is None:
        raise SystemExit("Could not find WordPress channel data")

    internal_link_map = build_internal_link_map(channel_element)
    published_post_count = 0
    published_page_count = 0

    for item_element in channel_element.findall("item"):
        post_type = element_text(item_element, "wp:post_type")
        post_status = element_text(item_element, "wp:status")

        if post_status != "publish":
            continue

        if post_type == "post":
            write_post(item_element, internal_link_map)
            published_post_count += 1

        if post_type == "page":
            write_page(item_element, internal_link_map)
            published_page_count += 1

    copied_uploads = copy_uploads_directory()

    print(f"Imported {published_post_count} posts")
    print(f"Imported {published_page_count} pages")
    print(f"Copied uploads: {'yes' if copied_uploads else 'no'}")


if __name__ == "__main__":
    main()
