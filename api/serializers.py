from rest_framework import serializers, status
from .models import Meal, Rating


class MealSerializer(serializers.ModelSerializer):
    class Meta:
        model = Meal
        fields = ['id', 'title', 'description', 'no_of_ratings', 'avg_rating']


class RatingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Rating
        fields = ['id', 'meal', 'user', 'stars']


#    def validate(self, data):
#        if data['stars'] < 1 or data['stars'] > 5:
#            raise serializers.ValidationError("Stars must be between 1 and 5.")
#        return data

#    def create(self, validated_data):
#        return Rating.objects.create(**validated_data)