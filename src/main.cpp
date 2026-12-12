#include <Geode/Geode.hpp>

/*
 * Object IDs Editor
 * -----------------
 * This mod packages the full documented Geometry Dash object ID table
 * (objects.json, 1-4539) inside the .geode package and exposes a main-menu
 * button that surfaces the summary in a dialog.
 *
 * The JSON itself is documentation/reference material shipped inside the
 * package; rendering it inside the game is left as a follow-up hook
 * (see README.md for the exact list of what still needs a hook before
 * the mod is considered complete).
 */

using namespace geode::prelude;

#include <Geode/modify/MenuLayer.hpp>

class ObjectIdsMod final : public Modify<ObjectIdsMod, MenuLayer> {
public:
    bool init() {
        if (!MenuLayer::init()) {
            return false;
        }

        log::debug("Object IDs mod loaded — shipping the documented 1-4539 object ID table");

        auto button = CCMenuItemSpriteExtra::create(
            CCSprite::createWithSpriteFrameName("GJ_likeBtn_001.png"),
            this,
            menu_selector(ObjectIdsMod::onObjectIds)
        );

        auto menu = this->getChildByID("bottom-menu");
        menu->addChild(button);
        button->setID("object-ids-button"_spr);
        menu->updateLayout();

        return true;
    }

    void onObjectIds(CCObject*) {
        FLAlertLayer::create(
            "Object IDs",
            "Shipped in this package: the documented Geometry Dash object ID table,\n"
            "IDs 1-4539 (see about.md and the objects.json resource).",
            "OK"
        )->show();
    }
};
