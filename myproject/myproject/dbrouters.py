class MainRouter:
    route_app_labels = {'admin', 'auth', 'contenttypes', 'sessions'}
    db = 'utility'
    
    def allow_migrate(self, db, app_label, model_name=None, **hints):
        if app_label in self.route_app_labels:
            return db == self.db
        else:
            return db != self.db
    def db_for_read(self, model, **hints):
        if model._meta.app_label in self.route_app_labels:
            return self.db
        else:
            return None
    def db_for_write(self, model, **hints):
        if model._meta.app_label in self.route_app_labels:
            return self.db
        else:
            return None
    def allow_relation(self, obj1, obj2, **hints):
        if ((obj1._meta.app_label in self.route_app_labels and
            obj2._meta.app_label in self.route_app_labels) or
            (obj1._meta.app_label not in self.route_app_labels and
            obj2._meta.app_label not in self.route_app_labels)):
            return True
        else:
            return False